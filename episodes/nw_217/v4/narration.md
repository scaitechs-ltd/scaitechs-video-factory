# Architecture Decisions People Can Find Again: Decision Records and C4 Diagrams for EAM: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1425. Estimated runtime at 150 wpm: 9:30 plus a 20 s end card.

## Part 1 (120 words, about 0.8 min)

### Hook

**NARRATION:** A new engineer asks a fair question. Why does our finance interface send orders one at a time? A parallel queue would be faster.

Nobody knows. So the team makes it faster. A month later, finance receives a cancellation, for an order it has never seen.

That was the reason.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

The story is invented, but you've probably worked in it. The team had documents. It didn't have the answer in the place where the question starts. So here's how to write a decision down on one page, how to hang it on a diagram, and how to keep it true for years.

## Part 2 (190 words, about 1.3 min)

### Which decisions deserve a page?

**MARK:** The page is called an architecture decision record. A short text about one choice: the situation, the decision, and what follows from it. Michael Nygard made the format popular in twenty eleven.

And it isn't only for software people. In November twenty twenty-five, the UK government published a framework for these records in the public sector. It asks for things like a date, a status, the context, the decision, and the people consulted. The framework itself says where its use is expected. For everyone else, it's a clear model, and it's free.

**CHALLENGER:** So now we document every decision? We'll never do any work.

**MARK:** Please don't. If you record everything, nobody reads anything. Ask three questions.

Is it expensive to reverse? Does it affect another team, or a supplier? And in two years, will somebody ask why?

Two yeses, and it earns a page.

In an asset management system, that's usually where the platform runs, and on which database. Which system owns the suppliers. How the interfaces work. And any custom code, with the reason why the standard product wasn't enough. The colour of a button can live without a biography.

## Part 3 (250 words, about 1.7 min)

### One page, always the same shape

**MARK:** Let's write the page that was missing. The numbers are invented too.

Start with the title, because it's the most important line. "Queue decision" tells nobody anything. "Finance orders use a sequential queue" is already the answer. Some people will read the title and go back to work. That's a success.

Then the context. Finance rejects a cancellation that arrives before its order. We send about four hundred orders a day, and the peak is ninety in one hour.

The decision. Orders leave Maximo through a sequential queue, one at a time.

Next, the options you rejected. A parallel queue is faster, but it doesn't keep the order of the messages. A nightly file is simple, but finance needs its orders on the same day. Write those down while people still remember. They save the next team from doing the same study again, with the same coffee.

Then the consequences, including the unpleasant one. One failed message stops the others, so an alert goes out after fifteen minutes.

And two lines that we've added ourselves. A review date. And "reopen when". Reopen this when finance can accept messages in any order, or when the peak passes five hundred orders in one hour.

I'm fond of that last line. It tells the clever new engineer exactly when the idea becomes right. It doesn't say no. It says: not yet, and here's the number.

If you don't want to design a template, there's a free one. The link is in the article.

## Part 4 (184 words, about 1.2 min)

### Four zoom levels

**MARK:** Now, where will people find that page? Not in a folder. They'll find it on a picture.

The C four model, by Simon Brown, gives the pictures an order. Think of a map on your phone. Country, city, street, house.

Level one is the context. Maximo, its users and its neighbours: finance, H R, a mobile contractor. Level two shows the big parts inside: Manage, the database, the queues. Level three opens one interface and shows its pieces. Level four is code, and it's rarely worth a drawing.

Start with the first two. They answer most questions. And draw level three only for the interface that everybody keeps asking about.

One word causes trouble. In this model, the big parts of level two are called containers. That isn't the same as a container on OpenShift. So say it in the key of the diagram, and save yourself one very confusing meeting.

Two habits help more than any tool. Give every diagram a title, a date and a key. And give every arrow a verb. "Sends approved orders" is a fact. "Interface" is a shrug.

## Part 5 (148 words, about 1.0 min)

### Put the number on the arrow

**MARK:** Here's the step that's easy to miss, and it's the heart of this video.

Our queue decision has a number. Record seven. Write that number on the arrow to finance.

Now the new engineer looks at the diagram and thinks: why one at a time? The arrow says: record seven. The engineer opens it, reads one page, and knows the reason. A few minutes. No meeting. No wrong change in production.

If you write your diagrams as text, the number is simply another word in the line. The article has an example, where one description produces both pictures, so they can't disagree with each other. If you try it in the vendor's browser playground, don't paste real server names or addresses. It's a public tool.

And if you draw boxes by hand, that's fine too. The number is what matters. And somebody who keeps it up to date.

## Part 6 (188 words, about 1.3 min)

### Replace, never rewrite

**MARK:** The world changes, so decisions change. How do you update a record? You don't.

You write a new one. On the old one, you change only the status: superseded by record twelve. The old reasons stay readable. One other line may move. If a review confirms the decision, set a new review date, and leave the rest alone.

**CHALLENGER:** Why keep the old ones, if they're wrong now?

**MARK:** Because they weren't wrong then. One day, somebody will want to know why the system looked like this for five years. The old record is the only honest witness you have.

When do you open the log? At an upgrade. With a new supplier. With a new interface. And after a serious incident. Put one question on the change form: which records does this touch?

There's also a small free program with the article. It reads the folder and prints an index. It finds a missing status, a number that was used twice, or a review date that has passed. It never changes a file. Run it once a month, or let it stop your build when it finds a problem.

## Part 7 (175 words, about 1.2 min)

### Is it worth it?

**MARK:** Does it pay? Invented figures again, so use your own.

In one year, a team reopens four old questions, because nobody can find the reason. Each time, five people spend three hours. That's sixty hours.

Now the other side. Twelve records, at one hour each. Two diagrams, four hours. And half an hour a month to keep it all true, which makes six. Twenty-two hours in the first year.

It won't prevent every debate. People enjoy some of them. But if it prevents only two of the four, you save thirty hours, and you've spent twenty-two. From the second year, only the new records and the care remain.

And that's without counting the queue that somebody made faster.

### Forty records nobody read

**MARK:** It can fail, of course. One invented team wrote a record for every choice, for six months. Forty of them, with titles like "Decision twenty-three". New people still asked their questions in the chat.

So the team kept twelve. It gave each one a title that states the answer. And it put the numbers on two diagrams.

## Part 8 (170 words, about 1.1 min)

### Tomorrow morning

**MARK:** Tomorrow morning, ask your team one thing. Which "why" comes back most often?

Take the three most common ones, and write three records. One page each. Then draw the system context, put the numbers on the arrows, and give the log an owner, and a deputy.

**CHALLENGER:** And if the person who knew the reason has already left?

**MARK:** Then write exactly that. "The reason is not known." It's honest. And it tells the next person that this choice may be reviewed. That's worth far more than a reason somebody invented on a Thursday.

### Close

**MARK:** A system for managing assets may last for ten or twenty years. Most of us won't sit next to it for that long. But we can leave a note on the arrow.

The example record, the diagram and the checking program are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The stories and figures were invented, and the sources were checked in December 2026. If you work in the public sector, read the government framework itself.
