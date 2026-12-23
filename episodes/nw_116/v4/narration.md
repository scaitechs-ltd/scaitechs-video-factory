# Moving IBM i Data to SQL SERVER and Azure: Replicate, Extract or Rewrite: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1524. Estimated runtime at 150 wpm: 10:10 plus a 20 s end card.

## Part 1 (168 words, about 1.1 min)

### Hook

**NARRATION:** The new dashboard is beautiful. It has a map. It has colours. And it says that last year, the company sold about a twelfth of what everybody thought.

The finance director looks at the screen for a long time. Then she opens the old system, the one with the green letters, and reads a much larger number out loud.

The room looks at the person who built the dashboard. He looks at the map.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The company and its sales are invented.

Nothing had failed. Every load had finished with a green tick. The data came from IBM i, which many people still call the AS 400, and it was going to SQL SERVER. Somewhere on the way, eleven months stayed at home.

So today, there are three ways to bring that data across, six traps on the road, and one habit that would have found this on the first day.

## Part 2 (364 words, about 2.4 min)

### Three routes, three reasons

**MARK:** People often start with the tool. Start with the reason.

The first route is a batch extract. Once a night, for example, you copy what you need into a waiting area. You put it in order there, and then you load it. The copy is some hours old. Microsoft's own tools, Integration Services and Azure Data Factory, can both read from the database inside IBM i. Nothing changes on the old system. It's low risk, and for reports, it's usually enough.

The second route is replication. The copy follows the original all the time, and it's only seconds or minutes behind. It usually does that by reading the journals. On IBM i, a journal is a diary, where the system writes down every change to a table. So the journals must be switched on. And somebody has to look after the replication, every day. It's a bit like a dog. It's lovely to have, but it isn't a one-time purchase.

And the third route is to rewrite or replace. Here you don't copy the data for a report. You move the whole application, and then you switch the old one off. The data goes across once, into a new shape. That's a programme, with the effort and the risk of a programme.

### Which one is yours?

**CHALLENGER:** We want it in real time. So it's replication.

**MARK:** Maybe. What will you do with it at eleven in the morning that you can't do with last night's copy?

If the answer is that another system needs it within minutes, then yes. Replicate. But check two things first. Does your IBM i team know journaling? And who will notice if it stops at the weekend?

If the answer is that somebody likes to see the numbers move, take the batch.

So ask what happens to the application. If it stays for years, and you want better reports, extract. If other systems are waiting for fresh data, replicate. If the platform is going away, replace.

You can also go in steps. Begin with the nightly extract. Learn the data. Build the reports. And only then decide whether you need more. Everything that you learn in the first step makes the next one cheaper.

## Part 3 (158 words, about 1.1 min)

### It's text, but not your text

**MARK:** Now the traps. They're waiting on all three routes, so it doesn't help to change direction.

The first is text. IBM i doesn't store letters in the way that Windows does. It uses another code, called EBCDIC. Normally that's converted on the way, and you never see it.

But every field has a small number that says which character set it uses. And there's one special number. 65535. It means "this is binary, please don't touch it". So the field isn't converted, and you receive something that looks as if a cat walked across the keyboard.

There may be perfectly good text inside. So look for those fields at the beginning, and set the right conversion for them.

### Tight numbers

**MARK:** The second trap is numbers. IBM i likes to pack them, to save space. Most drivers convert them for you. But check the decimals, and check the sign. A credit note that becomes an invoice is a very expensive minus.

## Part 4 (422 words, about 2.8 min)

### The year of all nines

**MARK:** The third trap is dates, and this one is full of history.

In older applications, a date is often just a number. Year, month and day, in one line. Or a single digit for the century, and then the rest.

And people had to say things that a date can't say. "We don't know yet." "Never." So they typed zeros. Or they typed nines, all the way across.

**CHALLENGER:** Can't the tool just convert them?

**MARK:** It can convert a date. It can't convert "we don't know yet". If you do it without thinking, you'll have a customer born in the year zero, and a contract that ends when the sun does. So decide what each of those values means. Ask the users. And write the rule down, because the same nines may mean two different things in two different tables.

### The file with twelve drawers

**MARK:** And now the fourth trap. This is the one from our dashboard.

On IBM i, a file can have several members. Imagine a cabinet with drawers. It's one file, with one name, but each drawer holds its own rows. In our invented company, somebody had made a drawer for each month, many years ago. It was very tidy.

But ordinary SQL opens only the first drawer. It doesn't warn you. It reads January, it finishes, and it says thank you.

To read the others, you create an alias. That's a small name that points to one member. One for each drawer. Then you can read them all.

**CHALLENGER:** Surely somebody would have mentioned the drawers?

**MARK:** Everybody who knows about them thinks that everybody knows about them. So ask the question. "Do any of these files have more than one member?" You'll see it in their faces.

### Rules in disguise, and spaces

**MARK:** The fifth trap is the logical file. It looks like a view, or an index. But it can also hold a rule. For example, it may show only the active customers. If you leave it behind, you lose the rule. If you copy it without reading it, you bring a rule that you don't understand. So read it, and write down what it leaves out.

And the sixth is the smallest thing in the world. A space.

Fields have a fixed length, so short values are filled up with spaces. A customer code with four spaces at the end, and the same code without them. You can't see the difference. The computer may. Then two tables that belong together don't find each other.

Decide whether you cut them off. And then do it everywhere, in the same way.

## Part 5 (221 words, about 1.5 min)

### They don't shout

**MARK:** What do these traps have in common? Most of them don't stop the load.

If something crashed, you'd repair it before lunch. But a wrong code or a wrong decimal doesn't crash. It turns up weeks later, as a total that's a little strange. And by then, three departments have used it in a presentation.

So don't wait for the shout. Go and look, every time.

### One habit

**MARK:** On every run, count the records on IBM i, and add up the important amounts. Load. Then do exactly the same on the other side. And compare.

But on IBM i, count every drawer. If you count only the first one, both sides agree, and both are wrong.

If they agree, people can use the data. If they don't, look today. Start with the encoding and the decimals.

**CHALLENGER:** Every run? We tested it carefully when we built it.

**MARK:** You tested the data that you had that week. Next month, somebody opens a new drawer. Nobody will tell you, because it's a normal thing to do on IBM i.

And keep the results. When somebody asks in the spring whether the numbers were right in the autumn, you can show them, and you don't have to remember. It isn't much work, either. You can automate the whole check, and only hear from it when something's wrong.

## Part 6 (191 words, about 1.3 min)

### Two numbers before Friday

**MARK:** So here's something for this week. You don't need a project for it.

Choose one table that already goes from IBM i to somewhere else. Most companies have one. Ask if it has more than one drawer. Then count all the rows on both sides, and add up one amount.

If the numbers are the same, write them down, with the date. That's the first line of your daily check.

If they aren't, you've found something before the finance director did.

### Close

**MARK:** The article is on the SCAITECHS website, with the three routes, the six traps and the daily check.

And the dashboard? They created the twelve small names, and the year came back. The finance director looked at the new number, and at the old green one, and nodded. She did ask for one more change. Under the map, there's now a small line of text. It says when the totals were last compared. She says it's her favourite part.

**NARRATION:** Thanks for watching. The company, the dashboard and the drawers were invented. Check the current documentation for your own versions, and compare your totals before anybody makes a decision with them.
