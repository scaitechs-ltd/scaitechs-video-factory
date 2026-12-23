# Still Running COBOL? Four Practical Options for IBM Mainframe and IBM i: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1476. Estimated runtime at 150 wpm: 9:50 plus a 20 s end card.

## Part 1 (142 words, about 0.9 min)

### Hook

**NARRATION:** There's a cake in the meeting room, with a number on it. Thirty-four. That's how many years she's looked after the billing program.

There are speeches. There's a gift voucher. And then, with a plate in his hand, the new manager asks a friendly question.

"So, what does it do on the last day of the year?"

She thinks about it, and she smiles. "Oh," she says. "That's a long story."

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The party is invented.

If your company still runs COBOL, on an IBM mainframe or on IBM i, which many people still call the AS 400, this film is for you. There are four options that come before a complete rewrite. They're smaller, they're safer, and you can stop after any of them.

## Part 2 (161 words, about 1.1 min)

### It isn't the program's fault

**MARK:** Let's be fair to the old system. It calculates prices. It sends the bills. It pays people. These systems tend to be fast and reliable, and that's exactly why they're still here.

The pressure comes from somewhere else. The experts retire. The documents are old. New tools can't easily read the data. And the business wants a web page, and what it has is a green screen, made for a terminal.

So somebody says, "Let's rewrite everything."

**CHALLENGER:** Isn't that the honest answer? Start again, and do it properly?

**MARK:** It's the answer that gets the most attention. It's also the one that most often runs into trouble. Because inside that program, there are years of rules that nobody has written down. If you rewrite it, you have to rediscover all of them. Usually one at a time, and usually from an angry customer.

So before that, there are four smaller moves. Keep it. Document it. Move the data. And modernise in steps.

## Part 3 (179 words, about 1.2 min)

### Keep it, but look after it

**MARK:** The first option is the least fashionable. If the application works, and the platform is supported, you can keep it. That's a real decision, and it can be the right one.

But "keep it" doesn't mean "don't touch it, and hope".

Check that the compiler and the runtime are still supported. Put the source code under version control, as you do with everything else. Make sure that you can build it and install it in the same way every time. And write tests for the important paths, so you know when a change has broken something.

And don't stop at the programs. The jobs that start them matter, and so do the schedules and the online transactions. On the mainframe, there's a whole world of job streams around the COBOL. On IBM i, there are the CL programs, the job descriptions and the job scheduler. If those live only in somebody's head, your version control is guarding half of the house.

This is the cheapest improvement you can make. And it makes everything else safer, whatever you decide later.

## Part 4 (249 words, about 1.7 min)

### Ask the system, then ask the people

**MARK:** The second option is to write down what it really does.

You don't start with the old documents. You start with the system. Which programs run in production? Not which programs exist. Which ones run. Then, who calls whom, and who reads which file, in which order. Then every field, with its format.

Tools can help with a lot of that.

Watch the fields, though. In COBOL, the same few bytes can have two different meanings, depending on the kind of record. It's a bit like a drawer that holds socks on weekdays, and tools on Sunday. A good dictionary says so.

### Two chairs

**MARK:** But then there's the last part, and no tool can do it for you. The business rules.

**CHALLENGER:** The rules are in the program. Can't we just read them there?

**MARK:** You can read what it does. You can't read why.

Imagine that the program says that if the code is seven, you subtract three per cent. The tool can find that line. But is it a law? Is it a discount for one customer, who left years ago? Is it a mistake that everybody got used to?

For that, you need two chairs, side by side. In one, somebody who reads COBOL. In the other, somebody who knows the business. They go through it together, and they write it down.

And do it while there are still people who can sit in those chairs. That's the real deadline. It isn't in the project plan. It's on a cake.

## Part 5 (291 words, about 1.9 min)

### Set the data free

**MARK:** The third option is to move the data, and leave the programs running.

A lot of mainframe data isn't in ordinary tables. It's in IMS, where records hang under other records, like a family tree. Or it's in VSAM files. That's often the biggest wall between you and a simple report.

So you move it into DB2. There's a DB2 on the mainframe, and there's one on IBM i. Then SQL, reports and other applications can read it, while the COBOL carries on with its work.

In IMS, a child record knows its parent, because it sits underneath it. In a table, nothing sits underneath anything. So the child has to carry the key of its parent with it. It's like a school trip. In the classroom, everybody knows who you belong to. Outside, you need a label.

The programs need a change as well. The old calls to the database become SQL, or they go through one small module that does the reading and writing for everybody.

### Three details that bite

**CHALLENGER:** That sounds almost easy. What goes wrong?

**MARK:** Three details, and they catch everybody.

Numbers. The mainframe packs them tightly. They have to become decimals with exactly the right precision.

Dates. Many are stored as plain numbers, or as text. Check them before you turn them into real dates, because some of them won't be.

And the alphabet. The mainframe puts letters before digits. ASCII, the code that most other systems know, does the opposite. So if the data later leaves the platform, check every program and every report that depends on the order.

So run the old way and the new way next to each other. Compare the counts, the keys and the totals. And then move the programs across, one by one.

## Part 6 (289 words, about 1.9 min)

### Steps that can stop

**MARK:** With the rules written down, and the data in DB2, the fourth option becomes realistic. You modernise in pieces.

You can show the green screens as web pages. There's software for that, and the article names one product. You can offer one function of the old system as a service, so that a new application can call it. You can build reports directly on the new tables, and not change one line of COBOL.

And you can replace functions, one at a time. When the new one goes live, the old program retires. No party needed.

You can also run COBOL on another platform, with a suitable compiler. But the data conversion and the night jobs need the same care there.

There's one rule for all of this. Every step should leave you with a working system, and with less risk than before. So if the money stops in March, you stop in March. And nothing is broken.

### Four questions

**CHALLENGER:** Fine. So which of the four is ours?

**MARK:** Ask yourselves four things.

Can you keep the platform and the people? If yes, keep it, and maintain it well. If not, plan to replace it gradually, or to move.

How often does it have to change? If it's rare, maintenance is enough. If it's all the time, modernise in steps.

Where's the value? If it's in the data, convert the data first. If it's in the logic, write down the rules first.

And how much risk can you carry? If it's only a little, take small steps, with pauses.

It's a guide for a conversation, and not a rule. And if you still can't decide, document first, and convert the data second. Those two help you, whatever you choose in the end.

## Part 7 (165 words, about 1.1 min)

### One hour, one program

**MARK:** So here's something for this week.

Find the person who knows the most about your oldest important program. Ask for one hour. Bring somebody from the business, and choose one question that only that person can answer today.

Then write the answer down, somewhere that other people can find it. Not in an email. One question. One page.

Next week, choose another one.

### Close

**MARK:** The article is on the SCAITECHS website, with the four options, the conversion of the data and the questions.

And the last day of the year? They found another slice of cake, and two chairs. It took her forty minutes to explain. It turned out that the program closes the year twice. Once for the bills, and once for a tax rule that ended long ago.

Nobody had ever asked.

**NARRATION:** Thanks for watching. The party, the program and its rules were invented. Check the current documentation for your own versions, and test every conversion next to the old system before you switch.
