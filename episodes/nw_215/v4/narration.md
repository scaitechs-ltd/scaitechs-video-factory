# Maximo and ServiceNow: Who Owns the Ticket, Who Owns the Work: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; REST = "rest". Read at about 150 words a minute.

Spoken words: 1384. Estimated runtime at 150 wpm: 9:14 plus a 20 s end card.

## Part 1 (100 words, about 0.7 min)

### Hook

**NARRATION:** The ticket says: resolved. The meeting room is still far too hot. And the person who reported it is on the phone again, rather less friendly than the first time.

Two systems were connected. Every message arrived. And the answer was still wrong.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

Today we connect ServiceNow, where people report a fault, with Maximo, where engineers repair it. You'll see who should own what, the four messages a person really needs, and how to prove every morning that no request is lost.

## Part 2 (90 words, about 0.6 min)

### Full synchronisation

**MEI:** An employee opens a ticket in ServiceNow. The meeting room is too hot. The service desk sends it to maintenance, which works in Maximo. Now the same problem exists twice.

So somebody says the magic words: full synchronisation. Copy every field, in both directions.

It sounds safe. Within weeks, the two copies disagree. Someone changes the priority here, and it jumps back over there. The ticket says resolved, while the engineer is still waiting for a part.

The technology did nothing wrong. Nobody had decided which system owns which fact.

## Part 3 (201 words, about 1.3 min)

### A promise, and a plan

**MEI:** Here's the difference that solves most of it. A ticket is a promise to a person. Who asked, what they were told, and when they expect an answer. A work order is a plan for an asset. Which asset, which engineer, which parts, and what it cost.

A promise and a plan. Two different things, so they can have two different owners.

ServiceNow owns the person, the promised answer, and the urgency. Maximo owns the engineer, the planned date, and the priority of the work. And the end is different too. In Maximo, the work is complete. In ServiceNow, the person agrees that it's solved. Anyone who has ever had a boiler repaired knows that those aren't always the same moment.

One field, one owner, one direction. Write the owner's name next to each field, before anybody writes a mapping. And if two teams both claim one field, you've probably found two fields with the same name.

**CHALLENGER:** What if our maintenance requests already start in Maximo?

**MEI:** Then you may not need ServiceNow in the middle at all. This split suits an organisation that uses ServiceNow for all its employees, and Maximo for its assets. It's a design choice, not a law.

## Part 4 (215 words, about 1.4 min)

### What must never wait

**MEI:** One thing first. Emergencies don't travel through this interface. A person trapped in a lift, a smell of gas, a fire. They need your emergency route, at once. A competent person decides which reports belong there.

### The way in

**MEI:** For the rest, many tickets never need an engineer. A person decides which ones do, or a simple rule.

Then there are two ways into Maximo. You can create a work order straight away. It's fast, and it's fine for trusted categories where you know the asset. But wrong requests become work orders too, and somebody has to cancel them.

Or you create a service request. Maintenance checks it, and a work order follows. One more step, but a safer start for most teams. IBM documents both steps for the REST interface, the web door into Maximo. Check the name of the action on your release.

### Two kinds of link

**MEI:** When the work order follows the request, look at the type of link between them. IBM's documentation for seven point six describes two. Related is only information. Follow-up can change the status of the record it came from. But according to that page, several follow-ups for one request can't.

So test what your system does before you send any status to ServiceNow. The status of the work order is often the cleaner source.

## Part 5 (179 words, about 1.2 min)

### Four messages

**MEI:** Now, what does the person in the hot room want to know? Not everything. In our example, four things.

We've accepted your job, and this is the planned date. We're waiting for a part, and this is the new date. An engineer has started. And: we think it's finished. Is it?

That's it. Nobody at a desk needs to hear that a labour line was approved.

Two statuses need care. Closed, in Maximo, is about cost and history. It may come weeks later. Don't wake anybody up for that one.

And cancelled is not a solution. That's what happened in our story from the beginning, which is invented. Another team already had the job, so the work order was cancelled. The mapping treated every final status as a success. And ServiceNow proudly told the person that the problem was solved.

So send cancelled work back to the service desk, and let a person explain. And let ServiceNow set the state of the ticket, with its own rule. Maximo reports facts about the work. It doesn't mark its own homework.

## Part 6 (222 words, about 1.5 min)

### Search first, then create

**MEI:** Each record has to carry the key of the other. In ServiceNow, there's a field for that, called the correlation I D. In Maximo, look for the external reference fields. The names are worth checking, so the article has a small read-only query that asks your own database.

Then follow this order. A ticket needs an engineer. Search Maximo for the ticket number. Only if nothing is found, create the request. Then write the Maximo number back on the ticket.

That search stops duplicates. Almost always. Two copies of the integration can search at the same moment, and both find nothing. So handle the messages for one ticket one after the other.

A second trap is on the ServiceNow side. Misspell a field in a query, and by default, ServiceNow ignores the part it doesn't understand. You asked for one ticket, and you may get tickets that have nothing to do with it. So always check that the record you received carries the number you asked for.

### The echo

**MEI:** And then, the echo. Maximo updates the ticket. ServiceNow sees a change, and sends it back. Maximo sees a change, and so on. Two computers saying "no, after you", all night long.

Two things stop it. Each field moves in one direction only. And neither side sends on a change that the integration user made.

## Part 7 (139 words, about 0.9 min)

### Fourteen changes, or four

**MEI:** Let's put numbers on it. They're invented. ServiceNow receives a thousand tickets a month. A hundred and eighty need a repair, and only those go to Maximo.

Each work order changes fourteen times, on average. Statuses, labour, materials, notes. Copy every change, and you send two thousand, five hundred and twenty messages. If every message causes one echo, it's five thousand and forty.

Send four milestones, and it's seven hundred and twenty. In practice fewer, because most jobs never wait for a part.

**CHALLENGER:** Messages are cheap. Why should I care?

**MEI:** Because each one is a chance to disagree. And because a ServiceNow administrator can limit the calls you make each hour. Go over it, and your calls are refused for a while. Ask which limit applies to your integration user, and wait as long as the answer tells you.

## Part 8 (238 words, about 1.6 min)

### Tomorrow morning

**MEI:** Tomorrow morning, put the service desk and maintenance in the same room. One page. Every field, one owner. If they argue, wonderful. It's cheaper today than after go-live.

Then ask somebody who writes well to write the four messages, in plain words.

And before you build, ask both vendors, and the ServiceNow Store, about a ready connector. We couldn't confirm a supported one from either vendor. If you find one, ask who supports it, for which releases, and whether you can switch fields off. Check the licences too, because an integration can change how users are counted. And keep personal data in ServiceNow, unless the engineer needs it.

### Nine, eight and one

**MEI:** When it's running, count every morning. ServiceNow sent nine tickets. Maximo holds eight. One is in the error list, waiting for repair. Nine. The day is explained, and you can have your coffee. If the numbers don't meet, somebody out there may be waiting for an engineer who doesn't know they exist.

### Close

**MEI:** Give the ticket one owner, and the work another. The person in the hot room will never notice your integration. That's how you'll know it's good.

There's a workbook with the field owners, the status map and the daily count, with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The figures were invented, and the sources were checked in December 2026. Test every status and every field on your own releases, before real tickets depend on them.
