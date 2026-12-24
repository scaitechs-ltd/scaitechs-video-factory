# 412 Building Alarms, 15 Real Jobs: Connect the BMS Without a Flood: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; BMS = "B M S"; CAFM = "CAF M"; IBM = "I B M"; MRI = "M R I"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1480. Estimated runtime at 150 wpm: 9:52 plus a 20 s end card.

## Part 1 (95 words, about 0.6 min)

### Hook

**NARRATION:** A building sent four hundred and twelve alarms to the helpdesk in one week. By Wednesday, the team closed them without reading. One of them was a failed pump.

Only fifteen of those four hundred and twelve alarms needed a job.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not safety or engineering advice, and the sources are in the article. A competent person decides for your own plant.

You'll learn which building alarms deserve a person, how long to wait, how to stop duplicates, and how to prove it on one site first.

## Part 2 (247 words, about 1.6 min)

### The week nobody read

**MARK:** A building management system, or BMS, controls heating and cooling, and raises alarms. Connecting it to the CAFM system sounds easy. One alarm, one job.

Our invented site did exactly that, on the day its new system went live. The helpdesk normally receives sixty jobs a week. Then four hundred and twelve more arrived.

Later, the team went through the list by hand. A hundred and thirty-eight alarms were only information, such as "timer started". That leaves two hundred and seventy-four.

A hundred and seventy-one went back to normal by themselves within minutes. That leaves a hundred and three.

Sixty-seven repeated a problem that already had an open job. That leaves thirty-six. And twenty-one were side effects of one failed controller.

Fifteen real jobs remain. The people weren't the problem. The rule was wrong.

Four simple rules remove three hundred and ninety-seven alarms, and none of them needs artificial intelligence.

### Keep life safety out

**MARK:** Before any rule, one hard limit. Life safety alarms do not belong in this connection.

Fire, gas, carbon monoxide, a person in a lift, a panic button. These alarms need their own approved systems and procedures.

Never let a filter, a delay or a job queue stand between such an alarm and the person who must react. A competent person decides how they're handled. A CAFM job may follow later, as a record of the repair.

Take the same care with process plant, medical areas and laboratories. Design the rules with the engineer who knows your plant.

## Part 3 (302 words, about 2.0 min)

### Three questions

**MARK:** An alarm says that a value is outside its limit. A job says that a person must act.

Three questions stand between an alarm and a job. Ask them for each type of alarm.

Can a person do something about it? If not, write it in a log. Does it matter before the next planned visit? If not, add it to that visit.

Would we learn about it in another way? If a job exists already, add a note there.

A server room that's too warm gets a call and a job at once. A dirty filter gets a note on the next visit. Silent sensors go on one daily list for the BMS engineer.

A failed pump with a standby running gets a job for the next working day. That one is easy to miss, because the standby pump works. Without a job, nobody notices until the second pump fails.

### How long to wait

**MARK:** A door stands open for a delivery, and a room gets warm for fifteen minutes. A short waiting time removes that alarm. But a waiting time also delays the real ones.

So choose the waiting time from the damage, not from the noise. Ask how long the problem can last before it costs something. Then wait for a small part of that time.

Say the stock in a cold room is at risk after two hours. Ten minutes of waiting leaves most of the time to react. The person responsible for the stock agrees that figure, not the CAFM team.

Some values move up and down around their limit. Use two limits there. The alarm starts at twenty-seven degrees Celsius, and ends only below twenty-five. Engineers call that gap a deadband.

Many building systems can do both things themselves. We haven't confirmed that for your product, so ask your BMS engineer.

## Part 4 (163 words, about 1.1 min)

### One problem, one job

**MARK:** One problem needs one job. Same asset, same alarm type, job still open? Add a note, and don't open another.

Then think of a common cause. When a controller loses power, all its sensors alarm together. Every sensor shouts, and only the controller has a problem.

So add a brake. If more than ten alarms arrive from one site within five minutes, open one job, called "Check the site". And tell the helpdesk by phone.

**CHALLENGER:** Couldn't that brake hide the one alarm that matters?

**MARK:** It must not. For alarm types with the decision "call at once", somebody is called each time, even if a job is already open. In a storm, urgent alarms still go through.

The filter also needs a list that connects two worlds. The BMS uses a short code. The asset register says "Air handling unit three, roof".

If an alarm has no matching asset, it goes to a daily list with an owner. An unmatched alarm must never disappear.

## Part 5 (241 words, about 1.6 min)

### In a real project

**MARK:** Many teams connect the BMS during a project: a new building, or a move to IBM Maximo, Maximo Application Suite or MRI Evolution.

For a new building, put the alarm list in the controls contract, to be delivered before handover. Load the assets first, and then the list.

Keep automatic jobs off until the plant is commissioned, because test alarms aren't faults. Until then, agree in writing who watches the alarms.

In a migration, translate the asset numbers. A Maximo asset number is unique only inside its site, so the key needs both the site and the number.

Move the open jobs first, and only then point the filter at the new system. Otherwise the filter finds no open job, and creates a second one. During the gap, a named person watches the alarms in the BMS.

Prove the list with a count. In an invented list, two hundred and forty alarms make jobs. Two hundred and twenty-eight match an asset in the new system. Nine belong to retired assets, and three have no match.

Together, that's two hundred and forty. Before cutover, the three need an owner, and the engineer confirms that the nine points no longer exist.

For an implementation, decide what the filter creates. In Maximo, that's a service request, which a person confirms. In MRI Evolution, it's a request or a task, so agree which.

Then cut the link in the test system, and see who notices.

## Part 6 (290 words, about 1.9 min)

### Replay, then four weeks

**MARK:** Before you connect anything, replay last month. Export one month of alarms, write the rules in a small table, and see which jobs they would create.

Read the list of short alarms too. A fan that fails for two minutes, eleven times in a week, is not noise.

Then run a pilot on one site, with a few alarm types. Today's alarm route stays in place, and the new list runs beside it.

In week one, the filter only writes a list. In week two, the helpdesk approves each job by hand. In weeks three and four, two alarm types create jobs automatically.

**CHALLENGER:** How do we know that it works?

**MARK:** Watch two numbers. First, the jobs that led to work. In our example, eleven of the fifteen jobs ended with a repair or an adjustment. That's seventy-three per cent.

Look at the other four, and change a rule.

Second, the calls that came first. If people in the building report a fault before the BMS does, an alarm is missing, or the wait is too long.

Agree a stop rule as well. If the filter opens more than twenty jobs in one day, automatic jobs stop, and the desk approves by hand again. Urgent types keep their phone call. A named person watches the alarms in the BMS.

And silence is not good news. It can mean a broken connection. Send one alarm from a harmless test point, every day at a fixed time. If its record doesn't arrive, somebody gets a message.

When a real alarm ends, don't close its job automatically. Add a note with the time. The room may be cool only because the evening came. The engineer decides, and writes the reason in the closing note.

## Part 7 (142 words, about 0.9 min)

### Tomorrow morning

**MARK:** Tomorrow morning, take thirty minutes with the engineer who knows your BMS. List your five most frequent alarm types, and ask the three questions for each one.

Write one decision beside each type: call at once, job, note, daily list, or log only. Check that life safety alarms have their own approved route.

### Close

**MARK:** If you keep one thing, keep this. An alarm is a value outside its limit, and a job is work for a person.

The article on the SCAITECHS website has the rules, a query to replay your alarms, and the full checklist. The query was run on eight invented alarms, not on a BMS or a maintenance product.

**NARRATION:** Thanks for watching. The site, the alarms and all the figures were invented. Waiting times and limits are examples, not recommendations for your plant. Test the connection on your own release.
