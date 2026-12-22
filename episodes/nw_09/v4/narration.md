# Hosting Maximo Application Suite 9.2: Cost, Risk and Exit Compared: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1524. Estimated runtime at 150 wpm: 10:10 plus a 20 s end card.

## Part 1 (92 words, about 0.6 min)

### Hook

**NARRATION:** From the twelfth of January 2027, European Union law stops cloud providers charging customers in the Union for switching away. There are a few exceptions.

Leaving still won't be free. The new cluster, the tests and the people are on your bill, not theirs.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not legal advice, and the sources are in the article.

You'll learn to compare hosting for Maximo Application Suite nine point two with three numbers instead of one: the cost, the risk, and the price of the way out.

## Part 2 (176 words, about 1.2 min)

### Three numbers

**ADA:** Most hosting comparisons have one number. The price. It's neat, it fits on a slide, and it leaves out the two questions that hurt later.

What will go wrong, and how much does that cost? And what will it cost to leave?

Start with cost, over five years. The suite licence is usually similar everywhere, so it rarely decides.

Four things do change. OpenShift, the platform under the suite. The hardware and the second site. The people. And the work before you start.

That last one hides well. If IBM runs the suite for you, as software as a service, a guide by AWS and IBM says that you convert an ORACLE or SQL SERVER database to DB2 first. Custom Java code has to become automation scripts. It's a real project, before the first comfortable day.

And with a managed OpenShift, ask about paying twice. The suite includes an OpenShift subscription, and the managed service charges for OpenShift as well. Whether you can avoid that depends on the provider and your contract. Get it in writing.

## Part 3 (231 words, about 1.5 min)

### An invented comparison

**ADA:** Let's put numbers on it. Every figure here is invented, for five years.

Three options are left: your own data centre, a managed OpenShift, and software as a service.

On cost alone, the data centre comes to two point seven million pounds. Managed OpenShift, two point five. Software as a service, two point seven two.

So the data centre and the service look almost equal. Toss a coin.

Now add the other two numbers. Leaving the data centre costs eighty thousand. Leaving the service costs two hundred and sixty thousand. The risks are different too.

With everything included, the data centre is at two point eight eight million. Managed OpenShift, two point six eight. The service, three point one one.

The two that looked equal are now two hundred and thirty thousand pounds apart. Put the coin away.

**CHALLENGER:** So managed OpenShift wins?

**ADA:** In this example, with these inputs. So let's try to break it.

The team believed that managed OpenShift needs a hundred and fifty thousand a year for people. Suppose the real number is two hundred and ten. Over five years, that adds three hundred thousand.

Now managed OpenShift costs two point nine eight million, and the data centre wins.

One belief changed the winner. And it wasn't the price of a virtual machine. It was how many people will really run the suite. Spend your time on that question.

## Part 4 (146 words, about 1.0 min)

### Give each fear a price

**ADA:** Next, risk. "Lock-in" is a word. "Security" is a word. You can't add words together, though many meetings have tried.

So for each risk, write down two guesses. How likely is it, in five years? And what would it cost? Then multiply.

In our invented example, the service might raise its price at renewal. A thirty per cent chance, of three hundred thousand pounds. That's ninety thousand in the table.

In the data centre, the key engineer might leave. A forty per cent chance, of a hundred thousand. That's forty.

**CHALLENGER:** But those percentages are just guesses.

**ADA:** They are, and that's fine. A guess on paper can be discussed and corrected. A fear in somebody's head can't.

There's one limit. Don't price everything. Safety, legal duties and the loss of data aren't sums of money to put beside the others. If an option fails there, remove it.

## Part 5 (218 words, about 1.5 min)

### What you can take with you

**ADA:** Now the way out. Here the suite has good news. It's the same software in every place, on the same OpenShift.

IBM's command line tool can back up an instance and restore it on another cluster, even with a new web address. But read the limits first.

You need a target cluster that already exists. IBM strongly recommends the same suite version and instance name on both sides. The backup is always a full one. MongoDB and DB2 are covered when they run inside the cluster, in the forms that IBM names. And of the applications, it covers Maximo Manage only. The guide says others will follow.

If your database is outside the cluster, its own tools move it.

So where's the real lock-in? Usually, it's in the things you put around Maximo. The queues, the small cloud functions, the sign-in. Each one is a small rebuild on the way out. They can still be a good choice. Just write them down on the day you make them.

### The night that lasts nineteen hours

**ADA:** Then there's the data itself. Another invented case: three terabytes, on a line of five hundred megabits per second that reaches seventy per cent of its speed.

That takes about nineteen hours. It's a long night.

So the attachments go first, days before. Only the changes move at the end.

## Part 6 (310 words, about 2.1 min)

### The European rule

**ADA:** Now the law, in plain words. The European Union has a regulation called the Data Act, number twenty twenty-three, slash, twenty-eight fifty-four. It has applied since the twelfth of September 2025. It protects customers in the Union, wherever the provider is based, and it covers infrastructure, platforms and software as a service.

Your contract can ask for at most two months' notice to start switching. Then comes a transition of at most thirty days. If that isn't technically possible, the provider has to explain why, and propose a period of no more than seven months. And after the transition, you have at least thirty days to collect your data.

Until January 2027, a provider may charge reduced switching charges. From the twelfth of January 2027, none, and that includes moving the data out.

But mind the edges. Ending a fixed term early can still cost money. Using two clouds in parallel is a different case. And services built mostly for one customer have lighter rules. The provider must tell you that before you sign.

There's also a proposal to change parts of this for some older contracts. As of December 2026, it's a proposal, not law.

**CHALLENGER:** We're in the UK. Do we get the same?

**ADA:** Not from that law. The Data Act is EU law, not UK law. In the UK, the Competition and Markets Authority is looking at the cloud market.

Its update for March to October 2026 says that AWS and Microsoft Azure make no transfer charge when you leave, and that they've written it into UK contracts. Those are voluntary actions, with their own conditions. The update has no such list for Google, IBM or ORACLE.

We didn't find a general UK ban with a date.

So don't wait for a law to give you an exit. A clause in your contract works today, in any country.

## Part 7 (189 words, about 1.3 min)

### Rehearse, then resign

**ADA:** The article has a twenty-four-week exit plan. It's an example, and the order matters more than the weeks.

Read the contract and list every part. Build the target. Make a first full copy. Rebuild the interfaces. Then rehearse the move. Only then give notice.

A notice starts a clock that you may not be able to stop. So give it after a rehearsal that worked, not before.

That has a price. In the example, you pay the old provider for about five weeks after the move. Put those weeks in the budget. They're your safety net.

And here's the mistake to avoid, in one more invented case. An organisation asked its provider for a full copy of its data, just to try. It received one file for each screen, without the history of changes.

The contract said that data will be returned. It didn't say in which form, how complete, or how fast.

At renewal, they added one sentence. Once a year, a full copy of the database, in its own format, within ten working days. The first copy turned up forty gigabytes of attachments that nobody had counted.

## Part 8 (162 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, open your hosting contract and look for three things. How much notice you give. In which format your data comes back. And what leaving costs, in a number, or in the words "no charge".

If one is missing, you've found the first item for your next renewal. Let your lawyer write the clause. Your job is to make sure nobody forgets the subject.

Then put the three numbers on one page: cost, risk and exit. Under them, write the one belief that would change the order, and the date when you'll look again.

### Close

**ADA:** A good hosting decision can be understood by somebody who wasn't in the room. A very good one also shows them the door.

The workbook, the exit plan and ten lines for your contract are with the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. The figures were invented and the law was read in December 2026, so check the current text with your own adviser.
