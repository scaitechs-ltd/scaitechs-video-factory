# Saved, but Not Yet in Maximo: Read-Only Apps and Changes That Wait: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1816. Estimated runtime at 150 wpm: 12:06 plus a 20 s end card.

## Part 1 (130 words, about 0.9 min)

### Hook

**NARRATION:** Ten o'clock, in a basement. A technician finishes a job, and taps Save. The phone says "Saved".

Twenty-five past ten, in an office. A supervisor looks at a different app, and calls the technician. "Why is that job still open?"

"It isn't. I closed it at ten."

"I'm looking at it now."

They're both telling the truth. And they're going to have this conversation again tomorrow.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the two articles behind this film. The people, the apps and all the figures are invented.

One of those apps only reads from Maximo. The other one sends changes to it. We'll find out where the job was at twenty-five past ten, and then we'll repair both sides.

## Part 2 (213 words, about 1.4 min)

### Where was the job?

**MARK:** Let's follow it with a clock.

At ten, the technician taps Save. There's no signal in the basement, so the phone keeps the change. "Saved" means saved on the phone.

At twenty past ten, the technician is back upstairs, and the change reaches Maximo. Now the job is closed.

But the supervisor's app doesn't look at Maximo. It reads a copy, refreshed every fifteen minutes. The last read was at a quarter past ten. It missed the change by five minutes.

The next read starts at half past. The load takes two minutes. So the supervisor sees a closed job at ten thirty-two.

Twenty minutes on the phone, ten minutes waiting for the next read, and two for the load. That's thirty-two minutes, and nothing was broken.

### One word, three meanings

**MARK:** The trouble starts with that word, "Saved". It can mean three things.

Kept, by the phone. Accepted, by a queue or an interface. Or applied. That's when Maximo has checked its rules, and really saved it.

Only the third one is the end. After the second one, Maximo can still say no.

**CHALLENGER:** Then make everything live. No copy, no waiting.

**MARK:** In a basement with no signal, live means that nothing gets through. And with a copy, there's always some delay. You just have to show it.

## Part 3 (379 words, about 2.5 min)

### First, the app that only reads

**MARK:** Start with the supervisor's side. Before anyone builds an app that only reads, try Maximo's own screens, with a security group that can only read, and a start page with one list. If that answers the question, build nothing.

If they don't answer it, write down one question, in the words of the reader. "Which jobs at my site are still open, and who has them?" That needs about eight fields. A full work order has many more, and each extra one has to be protected and tested.

Look twice at the free text. That's where people write names, phone numbers, and sometimes the code for the door.

And agree what "open" means. It can be several status values.

### Four thousand calls, or a hundred and twenty

**MARK:** Should the app ask Maximo each time, or read a copy?

Take eighty readers. Each opens the app ten times a day, and each view needs five calls to Maximo. Eighty times ten, times five. Four thousand calls a day.

Now the copy. It reads three lists, every fifteen minutes, for ten hours. That's forty refreshes, and a hundred and twenty calls, if the changes in each list fit in one page. And it stays the same if the readers double.

**CHALLENGER:** Why not read the Maximo database directly? No calls at all.

**MARK:** Because Maximo's security groups don't apply there, and a table can change with an update. You'd save the calls, and lose the guard at the door.

So the copy is a sensible start. Its price is age. Fifteen minutes, plus two for the load. Just before the next load arrives, the data can be seventeen minutes old. For planned work, that's fine. For an emergency call, it isn't.

So write it on the screen. "Data from ten fifteen." Not the time when the page opened. The time of the data. With that one line, our supervisor has a reason to wait before calling anyone.

### The job that never closes

**MARK:** Now a trap. Suppose the refresh asks Maximo for all the open jobs that have changed.

A job that's just been closed isn't open any more. So it never arrives. In the copy, it stays open for ever, and the technician gets a call every morning.

Ask for every change, whatever the status. And once a day, compare the full list of open jobs.

## Part 4 (285 words, about 1.9 min)

### Twelve sites in one key

**MARK:** Now, who may see what? In our invented company, a contractor who works on one site opened the app, and saw the open jobs of all twelve.

The app talks to Maximo with one integration user. That user could read every site. The app hid the other eleven on the screen, but its server still sent them.

Maximo sees one user, and you have many readers. So the rights of each reader have to be applied again, on the server. And the key to Maximo stays on that server. Never in the app, because whatever is on a phone can be read by the person who owns the phone.

**CHALLENGER:** But the app has no Save button. What can the key do?

**MARK:** Whatever Maximo allows. The app has no button. The key doesn't need one.

There's a query in the article that lists every right of that user beyond plain reading. It only reads, and it hasn't run on a real Maximo system, so test it on a copy. Then try to change something with the same rights, in a test system. You want to be refused.

### Only reading, and the licence

**MARK:** You may hear this in a meeting. "It only reads, so it doesn't need a licence."

It may need one. The people behind an interface can count, and not only the account. The same goes for changes that arrive through a queue. IBM has public documents about this, but I can't tell you what your own terms say.

So send IBM, or your partner, a drawing of the data flow, the number of people, and your version. Tell them if people outside your organisation will use it. Ask for a written answer, and build nothing until you have it.

## Part 5 (275 words, about 1.8 min)

### Ten filters, used twice

**MARK:** Back to the basement, and to the app that writes.

A technician takes ten filters from the store, and records them without a signal. That evening, the stock has fallen by twenty.

There's no thief. The first message arrived, and Maximo took ten filters from the balance. Then the connection dropped, before the answer came back. So the app sent it again, with a new reference. For Maximo, that was another ten filters.

The app makes the reference once, when the technician taps Save. Maximo keeps it, in a field that must be unique. Before a second attempt, the app looks for that reference. If it's already there, the app stops.

And where you can, send results, not movements. "The reading is five thousand, two hundred and ten." You can say that twice, and nothing happens. "Add ten to the reading." Say that twice, and you have a problem.

### The state that everybody forgets

**MARK:** So every waiting change needs a state that people can see. Waiting. Applied. Refused, with the reason in plain words. Conflict, when somebody else has changed the same thing.

And the one that teams forget. Unclear. The change was sent, and no answer came. It isn't a failure, and it isn't a success. It's a question.

**CHALLENGER:** Can't the app just keep trying?

**MARK:** If there's no connection, yes, with a longer pause each time. One minute, two, four, eight, sixteen. After thirty-one minutes of pauses, it makes the last attempt. If that fails too, it tells a person.

But if Maximo has refused the change because of a rule, don't repeat it. The same data will get the same answer. Maximo doesn't get tired and give in.

## Part 6 (266 words, about 1.8 min)

### Two people, one work order

**MARK:** While the phone was in the basement, somebody in the office may have edited the same job. Who wins?

"The last one" is easy to build. It also destroys work, very quietly.

Choose a rule for each kind of field. For logs, photos and labour, keep both, because both are true. The office owns priority and target dates, and the field owns readings. For the status, compare first. The app sends the value that it saw. If Maximo has a different one now, a person chooses. Somebody has to build that check, and test it.

Keep the order too, inside each work order. If the labour hours are refused, the completion of that job waits behind them. All the other jobs carry on.

And some messages must never wait in a queue. If somebody is in danger, or equipment isn't isolated, people use the phone, or the approved control. And an app that reads a copy must never tell anyone that equipment is safe.

### The evening count

**MARK:** How do you know that nothing has disappeared? You count.

On our invented day, people made a thousand changes. At six in the evening, nine hundred and forty are applied. Twenty-five are waiting, or unclear. Fifteen were refused. Twenty are in conflict.

Add them up. A thousand. So sixty aren't confirmed in Maximo yet, and thirty-five of those need a person.

**CHALLENGER:** And if it comes to nine hundred and ninety-eight?

**MARK:** Then two changes have vanished, and that's your alarm.

AI can group the refusals, and explain an error in plain words. It doesn't choose between two status values. That's for the planner.

## Part 7 (268 words, about 1.8 min)

### Monday, in flight mode

**MARK:** On Monday, you can test most of this in half an hour, in your test system.

Put a phone with your field app in flight mode. Close a test job, and write down the time. Does the screen say "not sent yet"? Or does it say "Saved", and smile?

Then switch the signal on. When does the job close in Maximo? And when does it close on the last screen where people look? Now you have a number for that gap.

And if a change is refused on a Friday afternoon, who finds out?

If you're planning something new, start small. For reading, take one question. Put the fields, the acceptable age and the number of readers on one page, and send it with the licence question. For writing, take one simple change, such as a work log entry. Give it a reference, a state and an evening count. Once the licence answer is back, run it for two weeks before you touch a status.

And if somebody asks the read-only app for "only one button", be polite. Then treat it as a new project.

### Close

**MARK:** The comparisons, the queries and the checklists are in two articles on the SCAITECHS website.

Our technician and our supervisor still have a delay between them. It's the same thirty-two minutes. But now one screen says "not sent yet", and the other says "data from ten fifteen". So nobody calls the basement.

There was no signal down there anyway.

**NARRATION:** Thanks for watching. The people, the apps and their figures were invented. Check IBM's documentation and your own agreement, and test outside production first.
