# From Spreadsheet Sprawl to Governed Data Quality: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1615. Estimated runtime at 150 wpm: 10:46 plus a 20 s end card.

## Part 1 (135 words, about 0.9 min)

### Hook

**NARRATION:** On Monday, there's one spreadsheet. It's called "Assets". It's a very nice spreadsheet.

On Tuesday, the owner sends it back, with comments. Now there are two.

On Wednesday, somebody makes a separate sheet for the missing values. On Thursday, there's one for corrections. On Friday, there's a file called "Assets, new, corrected, final, Friday".

Nobody has done anything wrong. And nobody can find the right one.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. That week is invented, but you may know somebody who's lived through it.

In the next few minutes, we'll look at why these files multiply, what they really cost, and where you are today, on a ladder with four steps. And then, which step to take next. Only the next one.

## Part 2 (210 words, about 1.4 min)

### In defence of the spreadsheet

**MEI:** Let me say something nice first. A spreadsheet is the right place to start.

At the beginning of a data migration, nobody knows anything yet. Which assets have no location? Which suppliers are in there twice? Which fields does the new system insist on, when the old one never cared?

For that, a spreadsheet is wonderful. Everybody has one. You can add a column whenever you like. You can filter, and count, and send it to somebody the same day.

**CHALLENGER:** So what's the problem?

**MEI:** The problem is what we ask it to do next. First it's a list. Then it has to be a database. Then it has to run a workflow. Then it's supposed to remember who changed what, and why. And then it has to produce the report for the board.

That's four jobs. Nobody ever asked the spreadsheet.

And there's a human side. The people who own the data often come from operations, engineering or finance. They feel at home in a grid. If you put a brand new tool in front of them, in the middle of a migration, it feels like a risk. So don't take the grid away from them. Let them review their records in a grid. But put the decisions somewhere safer.

## Part 3 (227 words, about 1.5 min)

### One sensible step at a time

**MEI:** Let's go back to our week, and look for the moment when it went wrong.

The team sends an extract. Sensible. The owner writes comments in it, and sends it back. Sensible. Somebody makes a sheet for the missing values, because the first one is getting crowded. Also sensible. Then the mapping changes, so the checks have to be built again. That's a pity, but it happens.

And then somebody makes a decision. In a meeting, or in a chat. "All right. We'll leave out the old ones." Everybody nods. And one person writes it down, in one copy.

There. That's the moment. That's where the truth gets lost. The files didn't do it. The decision went into one of them, and the others never heard about it.

Now do the same for locations. And for job plans, for spare parts, for suppliers, for open work. And then again for every rehearsal.

### Three signs

**MEI:** How do you know that it's started? There are three signs.

Somebody asks in a meeting, "Which one's the latest?" Two people give two different answers to the same question. And a correction that you made for the last rehearsal has to be made again for the next one.

If you've heard one of those this month, please don't look for the guilty person. There usually isn't one. The work has simply outgrown the tool.

## Part 4 (205 words, about 1.4 min)

### The costs that nobody sees

**MEI:** Everybody can see the files. And everybody complains about the meetings. But the bigger costs are hidden, and they come late, when they hurt the most.

Somebody spends a whole day correcting the wrong copy. A question that was settled in spring comes back in autumn. The same checks are built again, for every load. And nobody can say whether the data is getting better, because nobody kept last month's number.

Then an auditor asks, "Why was this record left out?" And you know that there was a good reason. You just can't prove it.

And the last one is quiet. One analyst understands how it all works. Everything's in her head, and in her formulas. And then she finds a new job.

**CHALLENGER:** People should simply be more careful.

**MEI:** They are careful. Careful people made every one of those files. This is what you get when a personal tool has to run a process that everybody shares.

And think of the status call. Somebody shares a screen, and scrolls. Most people are waiting for the one minute that's about them. You could have read almost all of it in a few minutes. So keep the meeting for the few decisions that really need a conversation.

## Part 5 (288 words, about 1.9 min)

### The ladder

**MEI:** So, here's the ladder. It has four steps. It doesn't matter which system you're moving to, or whose tools you use.

On the first step, you have shared files. If you want to know what's still open for assets, you open several of them. For a small migration with a few owners, that can be perfectly all right.

On the second step, you have one register. It's one list, with every issue, every change and every decision. Each of them has an owner and a state. You ask what's open for assets, and it's one filter. But somebody still types the numbers into the report.

On the third step, the checks run by themselves. Somebody has written each check once, as code, and it runs on every load. And each owner opens a dashboard, and sees only their own problems.

And on the fourth step, it's all connected. A check fails, and it opens an issue. Somebody decides, and the mapping changes. And when you close the issue, the next load tests whether it's really gone.

**CHALLENGER:** We want the fourth one. When can we have it?

**MEI:** I like your spirit. But not every project needs it. And each step has to pay for itself before you begin the next one.

If you want my favourite, it's the second. The article calls it the biggest single improvement for the least effort. It takes little technical effort. You need a list tool, and somebody who looks after its fields.

For the third step, you need people who can write SQL or Python. For the fourth, somebody has to connect the tools with each other. So look at who's in your team, and not only at the picture on the slide.

## Part 6 (279 words, about 1.9 min)

### Start where it hurts

**MEI:** Now, where do you begin? Not with the tool that you've always wanted to buy. Begin with the sentence that you hear most often.

If it's, "We can't find the latest decision," you need a register.

If it's, "We're building the same checks again," you need rules as code.

If it's, "The mapping changed, and nobody told us," you need one mapping, in one place.

And if it's, "Nobody owns the answer," then no software in the world will help you. You need names. One person for each kind of data, who's allowed to decide.

The article has a table with six of these sentences, and for each of them, it tells you what to read first.

And they fit together, like a circle. The rules find a problem. The register keeps track of it. The owner decides. The mapping changes. And reconciliation, that's the comparison of the old and the new, proves that it worked. Then the next load comes, and you go around again.

**CHALLENGER:** There are three of us. We can't build a circle.

**MEI:** Then don't. Take the register, and put names on it. That's enough for now. Later, add the rules, for one kind of data at a time.

### Four small numbers

**MEI:** And how will you know that it's working? Watch four small things.

How many open questions have no owner? How old is the oldest decision that's still waiting? How many of your problems are found by a machine, and not by a person? And how many hours a week do you spend in status meetings?

Don't worry about the exact values. Look at the direction. If those hours go down, and the machine finds more, you're climbing.

## Part 7 (271 words, about 1.8 min)

### Your first month

**MEI:** The article has a plan for the first month, and it's a gentle one.

Make a list of all the spreadsheets, with what each one is for, and who owns it. Find the question that people ask the most, and give its answer one home. Name one owner for each kind of data. Agree on three or four words for how serious a problem is, and what each word means for go-live. Choose a tool that you already pay for. And then try it with one kind of data. Bring its files in, once, and make the old ones read-only.

### If you only do one thing

**MEI:** And if that's too much for this week, do one thing. Move the decisions.

Leave all the files where they are. Open one list, in one place that everybody can reach. The next time that somebody says, "All right, we'll do it like that," write it there. What was decided, who decided it, and when.

That's the thread that all the other things can be tied to later.

### Close

**MEI:** The article is on the SCAITECHS website, with the ladder, the six sentences and the plan for your first month.

And what about our Friday file? "Assets, new, corrected, final, Friday"? They didn't delete it. It's still there, it's read-only, and it still has a nice blue header.

But on the following Monday, somebody asked, "Which one's the latest?" And for the first time, nobody opened a file. They opened the list.

**NARRATION:** Thanks for watching. The week and its files were invented. Choose the step that fits your own project, and check what your own tools and licences can do before you start.
