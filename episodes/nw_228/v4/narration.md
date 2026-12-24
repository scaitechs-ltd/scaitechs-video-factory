# Reading Maximo Manage Logs on OpenShift: Find the One Line That Matters: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); UTC = "U T C"; DB2 = "D B two" (built in). Read at about 150 words a minute.

Spoken words: 1342. Estimated runtime at 150 wpm: 8:57 plus a 20 s end card.

## Part 1: Hook (76 words, about 0.5 min)

### Hook

**NARRATION:** One error repeats a hundred and eighty times. Another appears only three times. The three are the reason nobody can work.

**ADA:** I'm Ada, an AI-generated presenter. This is general information, not advice, and the sources are in the article.

Today: how to read the logs of Maximo Manage on OpenShift. You'll get five steps that cut forty-eight thousand lines down to one, and four traps in the log command that hide the answer without telling you.

## Part 2: Echoes, and the right pod (197 words, about 1.3 min)

### The loudest error

**ADA:** Users can't save work orders. You open the log, and the same message fills the screen. "Work order was not saved."

It's true, and it's useless. It repeats what the users just told you on the phone.

The useful line is higher up. It appeared once, or a few times, some seconds earlier. Perhaps it came from another part of the system. Everything after it is an echo.

### Choose the pod

**ADA:** First, open the right log. In Maximo seven point six, there was a file on a server. In Manage, the work is divided between pods. A pod is a small running unit on OpenShift, and each one keeps its own log.

So start with the kind of problem.

A screen, a save or a sign-in: look at the user interface pods, or, in some set-ups, the one called "all". Planned work, escalations and scheduled jobs: the cron pods. Messages to other systems: the integration pods, and cron as well, if a job sends the queue. An update or a new field: the pod called max inst.

If two user interface pods are running, save both logs. The user's session was on one of them, and you don't know which.

## Part 3: Four traps (278 words, about 1.9 min)

### The clock and the ten lines

**ADA:** Now the four traps.

Trap one, the clock. The log command can add a time to every line. On OpenShift that's normally UTC, with a letter Z at the end. On a summer morning in London, twelve minutes past nine on the user's watch is twelve minutes past eight in the log.

Maximo's own time, inside the message, can follow yet another time zone. Note both when you start. Otherwise you'll read a very calm hour, very carefully.

Trap two, the ten lines. Ask for one pod by its name, and you see the whole current file. Ask for several pods by label, and you get the last ten lines of each. No warning. The article shows the option that asks for everything.

### The restart and the size

**ADA:** Trap three, the restart. When a container stops and starts again, you're reading the new one. It knows nothing about the crash. Ask for the previous one. You can go back only one.

Trap four, the size. The computer that runs the pod keeps a limited number of log files, and the command reads only the newest. When the pod is deleted, its files go too. For older lines, you need a central log store.

**CHALLENGER:** So if there's no error in the log, there was no error?

**ADA:** No. It means there's no error in the part you were shown. Check the clock, the ten lines, the restart and the size. Then you may say it.

And one warning. A log is confidential. It can hold user names, the contents of records, server names and pieces of SQL. Protect the file, remove what the receiver doesn't need, and delete your copy when the case is closed.

## Part 4: Five steps (245 words, about 1.6 min)

### Ask, cut, filter

**ADA:** You have the right log. Now cut it down, in five steps.

Step one, ask for the minute. "This morning" can be a hundred thousand lines. "Twelve past nine, user Brown, work order seven thousand and one" is a search. Ask for a screenshot too. Maximo often shows a message code, and the same code is in the log.

Step two, keep ten minutes. Two before the first complaint, and eight after. Look for the cause before the complaint.

Step three, keep only the errors. The article gives three patterns that find most of them: the error level, Maximo's own codes, and database codes.

### Group, and read the first

**ADA:** Step four, group. Two hundred lines that differ only in the record number are one error.

Step five, read the first group. First by time. Not first by size. That's the step people get wrong, because the big group looks so important.

Under a Java error there's a long tail of lines that begin with the word "at". Skip them. Look for the words "Caused by". If there are several, the last one in the block is the deepest. It often names the real problem in plain words, such as a full disk or a wrong password.

If the first group also appears on quiet days, note it, and move to the next.

There's a small free script with the article that does steps two to five on a saved file. It changes nothing, and it never connects to the cluster.

## Part 5: Three lines, one cause (243 words, about 1.6 min)

### The invented morning

**ADA:** Let's use it. The log is invented, and so are the numbers.

Twelve past nine, London, in summer. Work orders don't save. We have half an hour of log: forty-eight thousand lines. We keep the ten minutes around the problem, and sixteen thousand, one hundred and forty-seven remain. Of those, two hundred and fourteen are errors. Grouped, they make four kinds.

By size, the winner is "work order was not saved", a hundred and eighty times. Then outbound messages that couldn't be written, twenty-five. Then scheduled jobs that ended early, six. And at the bottom, one database error. Three times.

Now sort by time. The database error moves to the top. It came nineteen seconds before the first failed save.

### What the three lines said

**ADA:** It's DB2 error minus nine hundred and sixty-four. It means the database's transaction log is full. Think of the notebook where the database writes every change before it trusts it. The notebook has no empty pages, so changes fail.

Work orders, messages and scheduled jobs. Three complaints, one full notebook.

In our story, three teams had already started. One on the screen, one on the integration, one on the jobs. Each had real errors in its own log. Each was looking at its own largest one.

Then one person sorted by first appearance, and called the database administrator at twenty-five past nine. A long load had filled the transaction log. When it ended, all three problems stopped. One call instead of three investigations.

## Part 6: One user, and more detail (158 words, about 1.1 min)

### Follow one story

**ADA:** Sometimes the noise is other people. Many users write to the same log at once, so two neighbouring lines can belong to two strangers.

Maximo can add a correlation ID. That's a label that stays the same for one request. Search for the label, and you can follow one story from start to end. IBM described this for version seven point five, so check that it's switched on in your release.

**CHALLENGER:** Why not switch on debug for everything, and catch it next time?

**ADA:** Because you'd hide the answer under a million new lines, and slow the system down as well. Raise the level for one logger. Repeat the action once. Set the level back.

### If you call IBM

**ADA:** If you open a case, IBM's command-line tool can collect the logs into one archive. You can limit it to the application you need. Read what's inside before you send it. And tell IBM the minute, in UTC, with your first group of errors.

## Part 7: Tomorrow morning (145 words, about 1.0 min)

### Prepare, and close

**ADA:** The best log is the one you still have. So prepare in a quiet week.

Send logs to a central store, and agree with your security team how long to keep them. Give support people the right to read the logs, not the whole cluster.

And write a list of known harmless errors, with a reason for each. Every system has messages that appear daily and mean nothing. Once they're written down, a new one stands out.

Tomorrow morning, take yesterday's log. No crisis, no audience. Practise the five steps once, and write the time zone of each log on your support page.

The next time a screen fills with the same angry message, scroll up.

The commands and the log reader are in the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. Ask which error came first, not which one shouts the loudest.
