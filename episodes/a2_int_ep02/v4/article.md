# Integration Patterns That Hold Up in Maximo Application Suite 9: Four Failures, Injected on Purpose

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

Two interfaces run on the same Manage platform, built by the same team, for the same kind of partner. One has been silent for three years. The other raises a ticket every week. The difference is not the tool. It is what each design assumes about failure. This guide breaks both interfaces four ways (partner down, bad message, duplicate, order flip), shows what each pattern does, maps every pattern to the Manage component that implements it, and ends with a one-hour failure drill you can run in a test environment every month.

## 1. The two interfaces (synthetic)

| | Interface A: approved purchase orders to finance | Interface B: work orders to a maintenance contractor |
|---|---|---|
| Shape | Publish channel → outbound queue → HTTP endpoint at finance | Contractor's system calls the REST API every minute and downloads all open work orders; writes status updates back with REST |
| Payload | One order per message, finance fields only | The full open list, all fields |
| Retries | Manage's outbound queue, then Message Reprocessing | None; the next poll is the retry |
| Duplicate handling | Order number + revision checked by finance | None |
| Order handling | Change date compared by the receiver | Applied in arrival order |
| Owner | Named on both sides | "The integration team" |

Interface B was built in a week and passed testing with 50 open work orders. In production there are about 4,000; each download takes around 40 seconds and runs every minute. Neither design uses anything exotic. Both use supported tools.

> **Diagram for the illustrator (hero):** the two interfaces drawn in isometric, A in teal-green and B in amber, sharing one Manage block in the middle. Beneath them, a "test rig" with four labelled toggle switches (partner down, bad message, duplicate, order flip), each wired to both interfaces.

## 2. Failure one: the partner goes down

Both partner systems go offline for four hours.

**Interface A.** Publish channel messages keep arriving on the outbound queue. The endpoint call fails; the queue retries with a pause between attempts. When finance returns, about 120 orders drain in roughly eight minutes. Had the outage exceeded the retry limit, the messages would have moved to Message Reprocessing, still intact, waiting to be resubmitted. A queue-depth alert told the on-call analyst at the 15-minute mark that this was a known outage, not a mystery.

**Interface B.** The contractor misses four hours of polls. On return it downloads the full list, but status changes its engineers recorded offline collide with changes made in Manage during the outage. Someone spends an afternoon reconciling by hand.

**The pattern that held:** a durable store holds the message, something patient retries it, and an alert on depth makes a long outage visible. In Manage terms: an outbound queue with endpoint retries, Message Reprocessing as the safety net, and monitoring of queue depth, not just of pods.

## 3. Failure two: one bad message

A work order description contains a control character pasted from an email.

**Interface B.** The contractor's parser rejects the whole page. Because B downloads the full list every minute, the same record breaks every poll until someone edits the description. That is the weekly ticket.

**Interface A.** It sends only the fields finance needs, so the description never leaves Manage. When a genuinely bad order does arrive, the runbook applies: the alert fires within five minutes; an authorised analyst opens the message in Message Reprocessing, reads the error, and either corrects and resubmits it or removes it with a note to the partner; the queue continues.

**Lessons:**

1. Send only the fields the partner needs. Every extra field is a new way to fail.
2. Decide in advance who may set a message aside, and how fast, at any hour the interface matters.
3. On the receiving side, a parser that cannot read one record should skip and report it, not fail the batch.

**Sequential or continuous?** A continuous queue never stops on one error, but it does not keep order. Some flows need order: a credit note that reaches finance before its order is a real error. Use continuous queues where records are independent, sequential queues where order is a business rule, and make the stop short with alerting and a runbook. (IBM's support pages state that continuous queues for outbound work were officially supported from Manage 8.7.)

## 4. Failure three: the same thing twice

Duplicates are normal: networks retry, users click twice, recovering systems resend their last batch, and your own analysts resubmit batches from Message Reprocessing after partial successes. The only question is what the receiver does with the second copy.

**Interface A.** Every message carries the order number plus its revision. Finance checks that key before posting. The second copy is acknowledged and ignored: no double payment.

**Interface B.** No key. After a restart the contractor resends a batch of status updates, and one reopens a job that had already been closed.

**Idempotency in Maximo terms:**

| Direction | Key | Where it lives |
|---|---|---|
| Inbound (partner → Manage) | The caller's own reference for the business event | A field on the Manage record that must be unique (an existing external reference field, or a new one with a unique index) |
| Outbound (Manage → partner) | Business key + revision number or change date | In every message; the partner stores the last one processed |
| Resubmission from Message Reprocessing | Same keys as above | Unchanged, so a resubmit is safe |

The receiver should acknowledge a duplicate as success, not reject it. A rejection makes the sender retry again.

## 5. Failure four: the order flips

Two updates for the same work order leave in one order and arrive in the other: COMP stamped 10:02:07 arrives before INPRG stamped 10:01:55.

**Interface B** applies both in arrival order, and a finished job reappears on an engineer's list. **Interface A** carries the change date in every message; the receiver applies an update only if it is newer than what it already holds.

| Method | What it does | Cost | Use when |
|---|---|---|---|
| Sequential queue | Processes one message at a time, in order | Throughput; stops on error | Few, order-critical flows |
| Kafka keyed by record (the record's key as the message key) | Keeps order per key (for example per work order or per asset) | Design effort; key choice matters | High volume |
| Change-date check at the receiver | Drops stale updates | One comparison | Always, as a safety net |

Two details make the check reliable. Compare dates from the same clock: use the change date Manage records, not the sender's local time. And where two updates can share a second, carry a revision number too, so ties have a winner.

## 6. Patterns mapped to Manage components

| Pattern | Manage component | Notes |
|---|---|---|
| Event notification (tell a partner something happened) | Publish channel with an event filter, on an outbound queue | Filter at source; trim the payload |
| Command in (ask Manage to do something, later) | Enterprise service on an inbound queue | Message Reprocessing for failures |
| Question and answer, inbound | REST API on an object structure | Caller holds the retry; idempotency key on creates |
| Question and answer, outbound | Invocation channel | Manage waits; use sparingly |
| Batch | REST file import (preview, asynchronous, error file) | See the route guide in this series |
| Stream | Kafka as the message provider, keyed per record | Retention is a deadline (section 7) |
| Shared tables | Interface tables | Legacy: keep where they work, do not start new ones; on Maximo Application Suite 9 outside database access is a security design question |

## 7. Kafka: two jobs, and a clock

Kafka appears in Maximo projects in two different jobs:

1. **As Manage's message provider**, behind the integration framework's queues. Manage's own messages, consumed by Manage's own cron tasks.
2. **As a company-wide event backbone**, with many producers and consumers outside Maximo.

Give the two jobs separate topics, separate owners and separate retention settings, even if they share a cluster. Mixing them makes every retention or access change a negotiation.

**The clock.** IBM's documentation for Kafka integration in Manage states that processed messages are not deleted; they leave the topic only when the configured retention time passes. Manage consumes them through cron tasks, not message-driven beans, and a failed message is skipped through Message Reprocessing. The documentation also says the provider must be compatible with the Kafka 2.8.x client libraries, and that the `mxe.kafka.messagesize` property should match the broker's message size limit.

The consequence: a consumer that stops for longer than the retention period loses unread messages, with no error and nothing to reprocess.

**Worked example (synthetic).** Retention is 72 hours. A consumer stops at 20:00 on Friday after a failed certificate renewal. Lag reaches 20 hours on Saturday afternoon, 44 hours on Sunday and 70 hours by Monday evening. From about 20:00 on Monday, the oldest unread messages expire. An alert at half the retention (36 hours) would have fired at about 08:00 on Sunday, a day and a half before the first message expired.

Two refinements. Kafka removes data in whole log segments, so a message may survive somewhat past its retention time; never rely on that grace period. And measure lag in time, not only in messages: 50,000 messages of lag means hours on a quiet topic and minutes on a busy one. Most providers expose a time-based lag metric; if yours does not, compare the timestamp of the last consumed message with the clock.

Check lag and retention:

```bash
# Lag per partition for a consumer group
kafka-consumer-groups.sh --bootstrap-server <broker:port> --command-config client.properties \
  --describe --group <consumer-group>

# Retention for a topic
kafka-configs.sh --bootstrap-server <broker:port> --command-config client.properties \
  --describe --entity-type topics --entity-name <topic>
```

**Rules:**

- Retention longer than your longest credible outage (a long weekend plus a failed fix), with margin.
- Alert when lag time reaches half of retention.
- `mxe.kafka.messagesize` aligned with the broker limit.
- A provider compatible with the client level IBM documents.
- A known answer to "where is this data after a disaster?" Microsoft's reference architecture for the suite on Azure (updated August 2026) notes that data in the default in-cluster Strimzi Kafka is likely lost during disaster recovery, suggests a managed Kafka where that loss is unacceptable, and states that Azure Event Hubs is currently not supported through its Kafka endpoints.

## 8. Publish channels without the noise

A publish channel fires on every save of the record unless you filter it. In a synthetic estate, a work order channel produced about 48,000 messages a day, because every description edit or work log entry counted as a change. The partner needed status changes only. An event filter reduced the volume to about 3,100 a day.

Filter at source, with a processing rule or a small automation script on the channel's event filter. IBM's automation-script documentation for publish channels uses the `evalresult` variable: `False` publishes the event, `True` filters it out. Set it explicitly in both branches (illustrative; test on your release):

```python
# Publish channel event filter (automation script), illustrative
# Publish only when status or scheduled finish changed
wo = service.getMbo()
if wo.isModified("STATUS") or wo.isModified("SCHEDFINISH"):
    evalresult = False   # publish
else:
    evalresult = True    # filter out (do not publish)
```

Before and after, count what the channel actually sends per day (message tracking, or the partner's received count) so you can prove the drop: 48,000 to 3,100 in the synthetic case.

Trim the payload while you are there. A partner that needs a status and a finish date does not need the long description, every log entry and the full task list in every message. Smaller messages move faster and stay within the broker's size limit.

**Is a nightly full extract simpler?** For reporting, often yes. For operations, no: a contractor working from last night's list dispatches engineers to jobs that closed this morning. Match the pattern to how fresh the partner's decisions need to be.

## 9. Interface B, redesigned

1. **Push** status changes to the contractor through a filtered publish channel, so news arrives in seconds.
2. **Pull a delta** every 15 minutes as a backstop: only records changed since the last successful run, with the watermark stored on the contractor's side.
3. **Receive updates through a queued enterprise service**, each carrying a reference and a change date, so duplicates and stale updates are dropped.
4. **Name an owner** on both sides.

In the synthetic case, the weekly ticket stopped, and so did roughly 40 seconds of extract load every minute of every day.

> **Diagram for the illustrator:** before/after of interface B. Before: a loop arrow labelled "every minute, everything" between the contractor and Manage. After: three arrows: a thin push arrow (status changes), a dotted backstop arrow (delta, 15 minutes), and an inbound arrow through a queue icon with a small calendar-check badge (change date). An owner badge on each side.

## 10. The one-hour failure drill

Run this in a test environment every month and after every Manage update.

| Time | Inject | Expected result | Pass when |
|---|---|---|---|
| 00:00 | Point the outbound endpoint at a closed port for 15 minutes | Messages queue; retries happen; depth alert fires | Alert received; all messages delivered after restore |
| 00:15 | Send one record with a control character | Record set aside; others flow | Message Reprocessing shows one entry; partner receives the rest |
| 00:30 | Resubmit an already-processed message | Partner acknowledges and ignores it | No duplicate in the partner system |
| 00:45 | Send two updates with swapped change dates | Older update dropped | Partner holds the newer status |
| 01:00 | Review | Record results in the interface catalogue | Every test green, or a dated action |

For Kafka-backed flows, add a fifth test: stop a consumer and confirm the lag alert fires well before retention would expire.

## 11. Template to download

**Idea for a downloadable template: "Failure drill sheet" (spreadsheet).** One row per interface; columns for each of the four switches (plus the Kafka lag test), with the injection method, the expected result, pass/fail, the date run and the Manage release it ran on. A second sheet holds the idempotency design per interface (inbound reference field and its unique index; outbound business key and revision; how the receiver acknowledges a duplicate). Conditional formatting turns a row red when any test is older than 35 days or older than the last Manage update.

## 12. Pattern checklist

- [ ] Every interface records whether order matters, and why.
- [ ] Every outbound message carries a business key plus revision or change date.
- [ ] Every inbound create carries a caller reference stored in a unique field.
- [ ] Receivers acknowledge duplicates and drop stale updates.
- [ ] Publish channels have event filters and trimmed payloads.
- [ ] Queue depth, Message Reprocessing entries and Kafka lag are monitored with named owners.
- [ ] Kafka retention exceeds the longest credible outage; lag alerts at half of it.
- [ ] Kafka's two jobs use separate topics, owners and retention.
- [ ] Disaster recovery for Kafka data is decided and documented.
- [ ] The one-hour failure drill is scheduled monthly and after every update.

## Sources

- IBM, Maximo automation scripts documentation, publish channel scripting (event filter, `evalresult`): https://ibm-maximo-dev.github.io/maximo-autoscript-documentation/integration/publishevents
- IBM Docs, Integration by using Apache Kafka (Manage): https://www.ibm.com/docs/SSLPL8_latest/com.ibm.mif.doc/kafka/c_kafka_overview.html
- IBM Support, Maximo Manage outbound continuous queue support (modified 24 June 2026): https://ibm.com/support/pages/maximo-manage-outbound-continuous-queue-support
- IBM, Maximo REST API documentation, bulk operations: https://ibm-maximo-dev.github.io/maximo-restapi-documentation/crud/bulk
- Microsoft Learn, Deploy IBM Maximo Application Suite on Azure (updated August 2026): https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite
- Apache Kafka documentation, consumer groups and topic configuration: https://kafka.apache.org/documentation/

## Disclaimer

General information only. All organisations, figures and scenarios are synthetic. Scripts, commands and thresholds are illustrative: confirm behaviour against IBM documentation for your exact release and test in a non-production environment. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.
