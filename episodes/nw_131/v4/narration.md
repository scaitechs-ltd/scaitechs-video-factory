# Workflow Logs That Fix Themselves: Structured Logging and Automated Responders for Evolution: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1653. Estimated runtime at 150 wpm: 11:01 plus a 20 s end card.

## Part 1 (143 words, about 1.0 min)

### Hook

**NARRATION:** Helen reported a broken door on Monday. She's been waiting for an answer ever since. It's Thursday.

The email was never sent. The workflow that should have sent it stopped, somewhere in the middle, on Monday night. It didn't complain. It didn't tell anybody.

So Helen phones. And that's how the team finds out.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. Helen and her door are invented. We're talking about MRI Evolution, and MRI Software isn't affiliated with SCAITECHS.

A loud failure is annoying. A quiet one is worse, because you hear about it from the person that you've let down. So today, we'll give your workflows a voice. We'll send each failure to the right person. And we'll talk about how much you should let the machine repair on its own.

## Part 2 (248 words, about 1.7 min)

### What does it already tell you?

**ADA:** Let's start with what Evolution already writes down. There are four places in MRI's public guide.

The templates for scheduled tasks have a tab for logs. If a task couldn't be created, you can see it there. And the people on the list of notified users get a message. But it goes to the message box inside Evolution, and not to their email. So if they never open it, they never know.

You can also ask for events and notes at certain moments in the life of a task. Some fields can be marked as audited, so you can see what changed them, and when. And then there's Agora, the integration hub. It keeps events, a queue with a page for errors, and something with a wonderful name. Dead letters. Those are messages that failed validation, or were badly formed, or were rejected too many times.

**CHALLENGER:** Can we just clear out the dead letters?

**ADA:** Please don't touch them without MRI's guidance. Their guide says that it can break integrations.

### What we don't know

**ADA:** And there's a gap. The public guide doesn't describe what Workflow Pro logs. That's the workflow engine itself. So it's an open question, and you should take it to MRI. What does it log, and where? Can a workflow write to another database? And how long are the logs kept?

If a workflow can write its own log, let it. If it can't, a small job can look in those four places, read only, and collect what it finds.

## Part 3 (287 words, about 1.9 min)

### The same form, every time

**ADA:** Free text is lovely in a letter. In an error log, you can't count it, and you can't sort it. So use one form. When did it happen? How serious is it? Which workflow, and which step? Which record was it working on? And what went wrong?

Three rules make it useful. The error code comes from a short, agreed list. So the same fault always has the same code. The message follows a pattern, such as "missing calendar on this contract". And there are no people in it. Only keys and codes. No names, no email addresses, and no free notes.

And there's one more field that I'm fond of. When the workflow starts, it gets a number, and it carries that number through every step, and into every other system that it calls. It's called a correlation ID. One search, and you see the whole journey.

Keep this log in its own small database, next to Evolution. Never inside the Evolution database. The article has the table, ready to adapt.

### Bring it to one place

**ADA:** Then something has to collect the new rows, every few minutes, and take them to one central store. It can be a scheduled job in SQL SERVER. It can be a function, or a Logic App, in Microsoft's cloud. Any of the three works.

One detail matters. A row is marked as sent only when the central store has said, "Yes, I've got it." If it says nothing, the row stays, and you try again.

A cleaning job can delete old rows. But never empty the whole table in one go, or reset its numbering. The Logic App would then skip rows. You'd have built a quiet failure into the thing that finds quiet failures.

## Part 4 (249 words, about 1.7 min)

### Knock on the right door

**ADA:** Now you have the errors in one place. Who should hear about them?

An alert rule looks at the store on a schedule. It groups the errors by code and by workflow. If it finds some, it acts. There's a card in Teams. There's an email to the technical owner. And there's a ticket, in Azure DevOps or in Jira.

**CHALLENGER:** We already have an old webhook into Teams. Can we use that?

**ADA:** Check it. Microsoft retired the old connectors in Teams in May 2026, and the webhooks that were built on them. The article shows what to use now.

And be careful how you group. If you split the alerts by that correlation number, every single one is different. And each one is evaluated and billed on its own. That's an expensive way to be thorough.

### Forty tickets for one door

**ADA:** Let me tell you about another invented night. A contract had no calendar. That's all. One small thing that somebody had forgotten. And the same workflow failed on it, again and again, all night long.

In the morning, the team opened the queue, and found forty tickets. All with the same text. Somebody began to close them, one at a time, and thought about another career.

So before the router creates a ticket, it asks a question. Is there already an open one, with the same code, the same workflow and the same date? If there is, it adds a comment, and stops.

One fault, one ticket. And then somebody adds the calendar.

## Part 5 (396 words, about 2.6 min)

### Let the machine read first

**ADA:** And now, the part that everybody asks about. Can artificial intelligence help?

Yes, a little. It can read the error first. Is it a problem with the data? With the configuration? With an integration? Or was it just temporary? It can find the matching page in your runbook, which is your own list of known errors and how to repair them. And it can write a first draft for the ticket.

If the runbook has no page for it, the AI must say so, and not guess. Then somebody writes the missing page.

**CHALLENGER:** And if its draft looks perfect?

**ADA:** It still only proposes. A person reads it, and a person decides.

And be careful with what you feed it. The code, the workflow, the step, the message pattern. Replace the key of the record with another code. No names, no notes. Microsoft documents where its services process data, and that depends on the type of deployment. So choose that before you send the first prompt.

### What may repair itself?

**ADA:** Then there are the automatic repairs. And this is where a nice design can do real harm. So think of three levels.

Some things may run on their own. Trying again after a temporary failure, for example, with a limit. Or a short list of corrections, that somebody approved and tested beforehand. And each of them must be safe to do twice. If you press the button for the lift twice, you still get one lift. That's the idea.

Some things need a person with a name. Any change to the data that isn't on that short list. Anything with money or contracts. Anything that changes many rows. And every idea that comes from the AI.

And some things are never automatic. The dead letters, the queued messages, the configuration, and the structure of the database.

**CHALLENGER:** And if an approved repair goes wrong?

**ADA:** Then you'll be glad of the boring parts. A limit on the number of rows. A practice mode. A login that can run those repairs and nothing else. A copy of each row, before anything changes. A record of who approved it. And one switch that stops everything. One. Everybody should know where it is.

### A repair that's too busy

**ADA:** Look at the list of repairs regularly. If one of them runs every night, that isn't a success. It's a leak, and you've got a very good bucket. Go and repair the pipe.

## Part 6 (168 words, about 1.1 min)

### People are in there somewhere

**ADA:** Before you go live, think about people. A log, a ticket and a prompt are all ways of processing data, and some of it may be personal.

So establish your lawful basis, and carry out a data protection impact assessment where one is needed. The ICO, the UK regulator, has guidance on AI, and it's in the sources. Avoid the AI features that keep your prompts, unless your assessment covers them.

And if somebody hosts your Evolution for you, sending its data to a cloud service needs the agreement of the client, and of MRI. So read the contract first.

What applies in your own case is for your data protection lead, or a lawyer, to decide.

### Test it on purpose

**ADA:** And test the whole chain, in every environment. Write a false error, with its own code. Did it reach the store? Did the alert go off? Did it land in the right place? Do it again whenever you change something. An alarm that nobody has ever tried is only a decoration.

## Part 7 (162 words, about 1.1 min)

### One table, one alert, one channel

**ADA:** Please don't build all of this at once. Start small. One table. One alert. One channel in Teams. The AI and the automatic repairs can wait until your runbook has grown up.

And this week, do something even smaller. Look at who's on the list of notified users for your scheduled tasks. Then ask them, kindly, when they last opened that message box.

### Close

**ADA:** The article is on the SCAITECHS website, with the form, the alerts and the rules for safe repairs.

And Helen? In the better version of this story, the workflow still fails on Monday night. Things do. But on Tuesday morning, somebody sees a card in Teams, and phones her.

"I'm sorry about your door," he says. "We've seen the problem."

She hadn't even noticed yet.

**NARRATION:** Thanks for watching. Helen, the door and the forty tickets were invented. Check every product detail on your own release with MRI and Microsoft, and take legal and privacy questions to your own advisers.
