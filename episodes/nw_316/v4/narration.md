# Move a Large T-SQL Estate to the Cloud: Choose for Each Database: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 501. Estimated runtime at 150 wpm: 3:20 plus a 20 s end card.

## Part 1 (104 words, about 0.7 min)

### Hook

**NARRATION:** A team moves its order database to the cloud. Every table arrives. Every screen works. Then comes the last day of the month, and the invoice run stops.

**ADA:** I'm Ada, an AI-generated presenter. That team is an invented example. SCAITECHS is independent, and isn't affiliated with Microsoft, ORACLE, Amazon or Google.

So what went wrong? One procedure built a query as text, and that text named the finance database. No tool saw it. And the new home, Azure SQL Database, refused the query across databases.

Here's the message. Don't choose one cloud home for everything. Choose for each database, and let the code decide.

## Part 2 (179 words, about 1.2 min)

### Four kinds of home

**ADA:** Let's look at the homes, starting with a virtual machine. You run SQL SERVER yourself, so nearly all your code works as it is, if the machine runs Windows. On Linux, some features are missing. And the patching, the backups and the monitoring stay with you.

On ORACLE Cloud Infrastructure, plan for this first option. We found no managed SQL SERVER service in the ORACLE pages we read. Before you build there, get two answers in writing. May your own licences move there? And who gives you support?

The second home is a managed service. Azure has two. Managed Instance keeps scheduled jobs in T-SQL, and queries across databases. Its linked servers reach only the SQL SERVER family. Azure SQL Database needs the least care, but it accepts less of your old code.

Amazon and Google also sell a managed SQL SERVER, and each has its own limits. We didn't confirm Google's limits, so read its pages for your version.

And the last home is PostgreSQL. A translation layer called Babelfish can shorten the rewrite. It doesn't remove it.

## Part 3 (127 words, about 0.8 min)

### Five questions

**ADA:** Now take one database, and ask five questions.

One. Does anybody still use it? If not, archive it. That's the cheapest migration of all.

Two. Does its code reach outside? This question decides most. If two databases call each other, move them together, to a virtual machine or a Managed Instance.

Three. Does it need files, or the operating system? Then a virtual machine is the answer for now.

Four. How long is its version supported? Support for SQL SERVER 2016 ended in July 2026. Paid security updates, for critical problems only, are available until July 2029.

Five. What's the way back? Test it. Don't assume it.

If a database stands alone, with plain T-SQL, it's a fair candidate for Azure SQL Database, or another managed service.

## Part 4 (91 words, about 0.6 min)

### Back to the invoices

**ADA:** And our invented team? They searched the code for queries built as text. They moved the two databases to one Managed Instance. And they added the month end to the test plan.

### Close

**ADA:** The article on the SCAITECHS website compares the features, and names the parts of the bill. We checked the Microsoft limits on the 24th of December 2026. Limits change, so check your own version.

Move the tables, yes. But let the code choose the home.

**NARRATION:** This is general information, not advice. Your licence contract decides what you may move.
