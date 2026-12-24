---
title: Integration Patterns That Hold Up in Maximo Application Suite 9
lead: Design interfaces that survive a bad day. We break two example interfaces in four ways and show which design holds. You then get the Manage component for each pattern, safe Kafka settings, and a one-hour failure drill to run every month.
theme: maximo
photo: network
---
## Same Platform, Same Team, Different Result

Two interfaces run on the same Manage platform. The same team built both, for the same kind of partner. One has been silent for three years. The other raises a ticket every week. The tool is not the difference. The difference is what each design assumes about failure.

:::fig matrix
{"title":"Two Interfaces, Two Assumptions","alt":"Comparison of two invented interfaces. Interface A sends approved purchase orders to finance: publish channel, queue and HTTP endpoint; one order in each message with only the finance fields; retries from the queue and Message Reprocessing; duplicates checked by order number and revision; named owners. Interface B gives work orders to a contractor: the contractor downloads all open work orders by REST every minute, with all fields, no retry, no duplicate check and no named owner.","heads":["A: orders to finance","B: work orders to a contractor"],"rows":[{"icon":"route","label":"Shape","color":"blue","cells":["Channel, queue, HTTP endpoint","REST download every minute"]},{"icon":"package","label":"Payload","color":"teal","cells":["One order, finance fields only","The full open list, all fields"]},{"icon":"refresh-cw","label":"Retry","color":"purple","cells":["Queue, then Message Reprocessing","None: the next poll"]},{"icon":"key","label":"Duplicates","color":"coral","cells":["Order number and revision","No check"]},{"icon":"clock","label":"Order","color":"yellow","cells":["Receiver compares change dates","Applied as it arrives"]},{"icon":"user","label":"Owner","color":"green","cells":["Named on both sides","“The integration team”"]}],"note":"Invented example."}
:::

Interface B was built in a week, and passed its tests with 50 open work orders. Production has about 4,000. Each download takes around 40 seconds, and runs every minute. Both designs use supported tools. Neither is exotic.

## Failure One: The Partner Goes Down

Both partner systems go offline for four hours.

**Interface A** keeps placing messages on the outbound queue. The queue retries, with a pause between attempts. When finance returns, about 120 orders drain in roughly eight minutes. In a longer outage, the messages would move to Message Reprocessing, still complete, ready to be sent again. An alert on queue depth tells the analyst on call at minute 15.

**Interface B** misses four hours of polls. The contractor then downloads the full list. Status changes recorded offline by its engineers collide with changes made in Manage. Someone spends an afternoon comparing them by hand.

:::fig chain
{"title":"What Held: Store, Retry, Alert","alt":"A chain of four boxes for the design that survived: a publish channel creates the message, a durable outbound queue holds it, the endpoint is retried with a pause, and Message Reprocessing is the safety net. An alert on queue depth makes a long outage visible.","items":[["zap","Publish channel","creates the message"],["layers","Outbound queue","keeps it safe"],["refresh-cw","Endpoint retry","with a pause"],["wrench","Message Reprocessing","the safety net"]],"key":1,"good":"**Held.** An alert on queue depth shows a long outage.","bad":"**Failed.** The next poll was the only retry."}
:::

Watch the depth of the queue, not only the health of the pods.

## Failure Two: One Bad Message

A work order description contains a control character, pasted from an email.

**In Interface B**, the contractor’s program rejects the whole page. The full list is downloaded every minute, so the same record breaks every poll until someone edits the description. That is the weekly ticket.

**In Interface A**, the description never leaves Manage, because finance does not need it. When a bad order does arrive, the runbook applies. The alert fires within five minutes. An authorised analyst opens the message in Message Reprocessing and reads the error. They correct and resubmit it, or remove it with a note to the partner. The queue continues.

:::checklist
{"title":"Three lessons","items":[["filter","Send only the fields the partner needs. Every extra field is a new way to fail"],["user-cog","Decide in advance who may set a message aside, and how fast, at any hour that matters"],["scan-search","A receiver that cannot read one record should skip and report it, not reject the batch"]]}
:::

A continuous queue never stops on one error, but it does not keep the order. Some flows need order: a credit note that reaches finance before its order is a real error. Use a sequential queue where order is a business rule, and make the stop short with an alert and a runbook. Use a continuous queue where records are independent. 

IBM’s support pages state that continuous queues for outbound work are officially supported from Manage 8.7.

For each interface, write down which errors are retried, which are set aside, and who is called. Limit the right to edit a payload to named roles, and log every edit. REST traffic has no Message Reprocessing, so the caller needs its own error store with the payload, the BMXAA error code and a correlation ID.

## Failure Three: The Same Thing Twice

Duplicates are normal. Networks retry, users click twice, and recovering systems send their last batch again. Your own analysts resubmit batches after partial successes. What matters is how the receiver treats the second copy.

**In Interface A**, every message carries the order number and its revision. Finance checks that key before posting. The second copy is acknowledged and ignored, so there is no double payment.

**In Interface B**, there is no key. After a restart, the contractor sends a batch of status updates again. One of them reopens a job that was already closed.

A design that gives the same result the second time is called **idempotent**. It needs a key.

| Direction | Key | Where it lives |
|---|---|---|
| Partner to Manage | The caller’s own reference for the business event | A field that must be unique: an existing external reference, or a new field with a unique index. Test on a copy first: on some databases, empty values count as duplicates |
| Manage to partner | Business key plus revision number or change date | In every message. The partner stores the last one it processed |
| Resubmitted from Message Reprocessing | The same keys | Unchanged, so a resubmit is safe |

:::warn
**Acknowledge a duplicate as a success.** If the receiver rejects it, the sender retries again.
:::

## Failure Four: The Order Flips

Two updates for one work order leave in one order and arrive in the other. COMP (completed), stamped 10:02:07, arrives before INPRG (in progress), stamped 10:01:55. Interface B applies both as they arrive, and a finished job appears again on an engineer’s list. Interface A carries the change date. Its receiver applies an update only if it is newer than what it already holds.

:::fig columns
{"title":"Three Ways to Protect the Order","alt":"Three methods compared. A sequential queue processes one message at a time, costs throughput and stops on an error, and suits few flows where order is critical. Kafka keyed by record keeps the order for each key, needs design effort and a careful choice of key, and suits high volume. A change date check at the receiver drops old updates, costs one comparison, and should always be used.","cols":[{"title":"Sequential queue","icon":"list-checks","color":"blue","fit":"Few, critical flows","points":[["y","One message at a time"],["n","Less throughput"],["n","Stops on an error"]]},{"title":"Kafka, key per record","icon":"network","color":"purple","fit":"High volume","points":[["y","Order kept for each key"],["n","More design effort"],["-","The key choice matters"]]},{"title":"Change date check","icon":"calendar-check","color":"green","fit":"Always, as a safety net","points":[["y","Drops old updates"],["y","Costs one comparison"]]}]}
:::

Two details make the date check reliable. Compare dates from the same clock: for messages from Manage, use the change date that Manage records. For updates from a partner, compare the time from the partner’s server with the last one you applied from that partner. Do not use the time on an engineer’s device. And carry a revision number too, because two updates can share a second.

## Match Each Need to a Manage Component

Ask four questions first. Who starts the exchange? What happens if the receiver is down? Does the sender need an answer inside its own transaction? Does order matter? If the answers point to two patterns, split the interface into two.

| Need | Manage component | Note |
|---|---|---|
| Tell a partner that something happened | Publish channel with an event filter, on an outbound queue | Filter at source and trim the payload |
| Ask Manage to do something later | Enterprise service on an inbound queue | Failures go to Message Reprocessing |
| Ask Manage and get an answer | REST API on an object structure | The caller retries. Creates need a key |
| Ask a partner and wait | Invocation channel | Manage waits, so use it sparingly |
| Load a batch | REST file import | Preview, background run and error file |
| Stream events | Kafka as the message provider, with a key for each record | Retention is a deadline |
| Share tables | Interface tables | Keep where they work, but do not start new ones |

Interface tables need outside access to the database. On Maximo Application Suite 9 that is a security design question. For analytics and high-volume reads, copy the data to a reporting store instead of paging through the API every night.

:::fig quad
{"title":"What Changes Under an Outbound Channel","alt":"Four changes for outbound integration in Maximo Application Suite 9. Queues: built-in JMS in its own server bundle, an external provider, or Kafka, instead of the WebSphere bus. Endpoint handlers: HTTP, Kafka, JMS, file, web service or script. Network: calls leave from OpenShift pods, so partners must allow new addresses. Certificates: imported into the Manage workspace.","items":[["layers","Queues","Built-in JMS bundle, external JMS or Kafka","blue"],["plug","Handlers","HTTP, Kafka, JMS, file, web service or script","teal"],["network","Network","Calls leave from OpenShift: new addresses for partners","coral"],["shield-check","Certificates","Imported into the Manage workspace","purple"]],"bg":"ice"}
:::

## Kafka Has a Clock

Kafka does two different jobs in Maximo projects. It can be **Manage’s message provider**, behind the queues of the integration framework. It can also be a **company-wide stream of events**, with many producers and consumers outside Maximo. Give the two jobs separate topics, owners and retention settings, even on one cluster.

IBM’s documentation states that processed messages are not deleted. They leave the topic when the configured retention time passes, or earlier if the topic also has a size limit (`retention.bytes`). Cron tasks (scheduled jobs in Manage) consume the messages. A failed message cannot be deleted from Manage. You must skip it in Message Reprocessing to release the queue.

:::warn
**A consumer that stops for longer than the retention period loses unread messages.** There is no error, and nothing to process again.
:::

In this example, retention is 72 hours. A consumer stops at 20:00 on Friday, after a failed certificate renewal.

:::fig bars
{"title":"A Quiet Weekend Uses Up the Retention","alt":"Bar chart of consumer lag in hours after a stop at 20:00 on Friday. Saturday afternoon 20 hours, Sunday 08:00 36 hours when the alert should fire, Sunday afternoon 44 hours, Monday evening 70 hours. Messages start to expire at 72 hours, about 20:00 on Monday.","items":[["Saturday afternoon",20,"20 h"],["Sunday, 08:00",36,"36 h: alert fires"],["Sunday afternoon",44,"44 h"],["Monday evening",70,"70 h"],["Monday, 20:00: loss",72,"72 h",true]],"why":"An alert at half of the retention leaves a day and a half to act.","note":"Illustrative figures. Lag of the oldest unread message."}
:::

Kafka removes data in whole log segments, so a message may survive a little longer. Never rely on that. Measure lag in time as well as in messages: 50,000 messages can mean hours on a quiet topic and minutes on a busy one. If your provider has no time-based metric, compare the timestamp of the last consumed message with the clock.

```bash
# Lag per partition for a consumer group
kafka-consumer-groups.sh --bootstrap-server <broker:port> \
  --command-config client.properties \
  --describe --group <consumer-group>

# Retention for a topic
kafka-configs.sh --bootstrap-server <broker:port> \
  --command-config client.properties \
  --describe --all --entity-type topics --entity-name <topic>
```

- **Set retention** longer than your longest credible outage, such as a long weekend plus a failed repair, with a margin.
- **Match the size limits.** The `mxe.kafka.messagesize` property should equal the message limit of the broker.
- **Check the version.** IBM documents that the provider must be compatible with the Kafka 2.8.x client libraries.
- **Plan for a disaster.** Microsoft’s reference architecture for the suite on Azure (updated August 2026) notes that data in the default in-cluster Strimzi Kafka is likely lost during disaster recovery. It suggests a managed Kafka where that loss is not acceptable. It also states that Azure Event Hubs is currently not supported through its Kafka endpoints.

## Silence the Noise on Publish Channels

Without a filter, a publish channel fires on every save of the record. In our example, every edit of a description and every work log entry counted as a change. The partner needed only status changes.

:::fig change
{"title":"Filter at the Source","alt":"Before and after an event filter on a work order channel. About 48,000 messages a day become about 3,100. Every save becomes only a changed status or finish date. The full record with long description and logs becomes only the fields the partner needs.","left":"No filter","right":"Event filter","rows":[["trending-up","About 48,000 messages a day","trending-down","About 3,100 messages a day"],["repeat","Fires on every save","target","Fires on status or finish date"],["package","The full record","list-checks","Only the fields needed"]],"note":"Illustrative figures."}
:::

Use a processing rule, or a small automation script on the event filter. IBM’s scripting documentation uses the `evalresult` variable: `False` publishes the event, and `True` filters it out. Set it in both branches, and test on your release.

```python
# Publish channel event filter (automation script), illustrative
# Publish only when status or scheduled finish changed
wo = service.getMbo()
if wo.isModified("STATUS") or wo.isModified("SCHEDFINISH"):
    evalresult = False   # publish
else:
    evalresult = True    # filter out (do not publish)
```

Count what the channel sends each day, before and after, so that you can prove the drop.

A nightly full extract is often simpler for reporting. It is wrong for operations: a contractor who works from last night’s list sends engineers to jobs that closed this morning.

## Rebuild the Noisy Interface

:::fig steps
{"title":"Interface B, Redesigned","alt":"Four parts of the new design for interface B: push status changes through a filtered channel, pull only changed records every 15 minutes as a backstop, receive updates through a queue with a reference and a change date, and name an owner on both sides.","items":[["zap","Push status changes in seconds"],["refresh-cw","Pull only changes, every 15 minutes"],["shield-check","Queue the updates, with key and date"],["users","Name an owner on both sides"]],"cols":4,"bg":"green"}
:::

The 15-minute pull is a backstop. It asks only for records changed since the last successful run, and the contractor stores that point in time. In the example, the weekly ticket stopped. So did 40 seconds of extract load in every minute.

Five designs often cause the same trouble again.

- **Chains of calls that wait.** Every link adds delay and a new failure point. Put a queue where the answer is not needed at once.
- **Desktop tools as interfaces.** A macro that one person runs every Monday works until that person is away.
- **Aggressive polling.** It costs capacity and hides failures in normal noise.
- **One object structure for every partner.** A change for one affects them all. Give each interface its own.
- **Mapping in several layers.** Every change becomes an investigation by three teams. Choose one place.

## Run a One-Hour Failure Drill

Run this in a test environment every month, and after every Manage update.

| Time | What you inject | Pass when |
|---|---|---|
| 00:00 | Point the outbound endpoint at a closed port for 15 minutes | The depth alert arrives, and all messages are delivered after the repair |
| 00:15 | Send one record with a control character | Message Reprocessing shows one entry, and the partner receives the rest (on a sequential queue, after you set it aside) |
| 00:30 | Resubmit a message that was already processed | The partner acknowledges it, and there is no duplicate |
| 00:45 | Send two updates with swapped change dates | The partner holds the newer status |
| 01:00 | Review and record the results in the catalogue | Every test passes, or has a dated action |

For flows on Kafka, add a fifth test. Stop a consumer, and confirm that the lag alert fires well before the retention ends.

:::checklist
{"title":"Before you call a design finished","items":[["clock","Every interface records whether order matters, and why"],["key","Messages carry a business key plus a revision or change date"],["target","Every inbound create stores the caller’s reference in a unique field"],["circle-check","Receivers acknowledge duplicates and drop old updates"],["filter","Publish channels have event filters and small payloads"],["bell","Queue depth, failed messages and Kafka lag have named owners"],["hourglass","Retention exceeds the longest outage, with an alert at half of it"],["archive","Disaster recovery for Kafka data is decided and written down"]]}
:::

Next, compare the [inbound](/insights-maximo-inbound-routes) and [outbound](/insights-maximo-outbound-routes) routes, plan [secure data exchange](/insights-maximo-secure-data-exchange), and record your choices with [lightweight governance](/insights-maximo-integration-governance).

## Sources

- [IBM: Automation scripts for publish channels (event filter, evalresult)](https://ibm-maximo-dev.github.io/maximo-autoscript-documentation/integration/publishevents)
- [IBM Docs: Integration by using Apache Kafka in Manage](https://www.ibm.com/docs/SSLPL8_latest/com.ibm.mif.doc/kafka/c_kafka_overview.html)
- [IBM Docs: The Kafka end point handler and its properties](https://www.ibm.com/docs/en/SSLPL8_cd/com.ibm.mif.doc/gp_intfrmwk/r_handler_kafka.html)
- [IBM: Performance notes, running the integration framework with Kafka](https://ibm-mas.github.io/mas-performance/mas/mif-kafka/bestpractice)
- [IBM Support: Outbound continuous queue support (modified 24 June 2026)](https://ibm.com/support/pages/maximo-manage-outbound-continuous-queue-support)
- [IBM Support: How the continuous outbound queue behaves](https://www.ibm.com/support/pages/continuous-outbound-queue)
- [IBM Docs: Integrating with external systems, including JMS options](https://www.ibm.com/docs/SSRHPA_cd/appsuite/upgrade_eam_to_mas/t_integration.html)
- [IBM: Maximo REST API guide](https://ibm-maximo-dev.github.io/maximo-restapi-documentation/)
- [IBM: Maximo REST API guide, bulk operations](https://ibm-maximo-dev.github.io/maximo-restapi-documentation/crud/bulk)
- [Microsoft Learn: Deploy IBM Maximo Application Suite on Azure (updated August 2026)](https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite)
- [Apache Kafka documentation](https://kafka.apache.org/documentation/)
- [Bruno Portaluri, MaximoDev: Integration Framework articles](https://bportaluri.com/pages/integration-framework/)
- [Bruno Portaluri, MaximoDev: A custom REST service with an automation script](https://bportaluri.com/2021/04/rest-service-automation-script.html)
