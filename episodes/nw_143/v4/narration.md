# Data Decisions Without the Meeting Marathon: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1649. Estimated runtime at 150 wpm: 10:60 plus a 20 s end card.

## Part 1 (128 words, about 0.9 min)

### Hook

**NARRATION:** Twelve people are sitting in a room. On the screen, there's one empty cell.

"So," says somebody. "If the criticality is blank, what does it mean?"

They discuss it for forty minutes. There's a good argument for "low". There's a very good argument for "unknown". Somebody draws something on the whiteboard.

Then a quiet voice says, "Shouldn't we ask Helen?"

Helen knows. Helen isn't in the room. Helen's in another meeting.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. Helen, the twelve people and the figures are invented.

Today, we'll settle questions like that one in writing. One person, one date, a few minutes. And we'll keep the meetings for the few questions that really need a room.

## Part 2 (198 words, about 1.3 min)

### Small questions, every day

**MEI:** A migration is full of small decisions. Do we move this old closed record? These two locations are the same, so which one stays? What does a blank field mean in the new system?

None of them is difficult. But on a large project, there are new ones every day, and they belong to many different people.

So we do the natural thing. We hold a meeting. It's once a week. Then it's twice a week. Then it's every day, at half past nine, and somebody brings biscuits.

And still, the right person isn't there. The answer ends up in somebody's notes. Three weeks later, the same question comes back, a bit older. Or a load runs with the old rule. Or, at the very end, nobody can sign, because nobody can show who agreed to leave those records out.

**CHALLENGER:** At least in a meeting, everybody hears the answer.

**MEI:** Everybody who's there. And everybody who's listening, at that moment, and not answering an email. So here's another way to think about it. Treat a decision like a piece of data. It has an owner. It has a date. It has a status. And you can find it again.

## Part 3 (247 words, about 1.6 min)

### Who's allowed to say yes?

**MEI:** People can only decide without a meeting if everybody knows who decides. So for each kind of data, for assets, or for suppliers, you name five roles.

The most important one is the owner. That's a manager from the business. The owner approves the rules, and what's left out, and signs at the end.

Next to the owner, there's a steward. The steward knows the data, and decides the everyday things. And keeps the log of decisions, too.

Then the experts, who correct records and answer questions. The migration lead, who looks after the plan, the loads and the evidence. And the engineers, who build it and run it.

Put that on one page. There's a well-known kind of table for it, called a RACI matrix. It says who does the work, who's accountable, who's asked, and who's told. And for each activity, there's exactly one accountable person. Not two. If two people are accountable, each of them is waiting for the other.

**CHALLENGER:** We don't have that many people. I'd have the same name everywhere.

**MEI:** That's all right. One person can look after several kinds of data. But every kind of data has a name.

And three small things make it work. Give the steward real time for it. Not "on top of everything else". Let the steward settle the routine questions alone. And name a deputy for each owner and steward. Otherwise, your whole migration goes to the seaside with Helen, for two weeks in August.

## Part 4 (261 words, about 1.7 min)

### Six lines, and you're done

**MEI:** So how do you write a decision down? Software teams have done this for a long time. They keep short notes about their design decisions. We can borrow that. It isn't a formal document. It's one entry in a log.

Let's write the one about the empty cell.

The title is the decision, and not the question. So not "Blank criticality, to be discussed". But "A blank criticality is loaded as unknown". You read the title, and you already know.

Then what it's about. Assets. Then the evidence. Here's the list, there are two hundred and six of them. Then the options. We looked at "low", and we looked at "unknown". Then the decision itself. What, who and when. And finally, what has to change now. The mapping, in this case, and one of the checks.

That's six small pieces. You can write it in minutes. And it saves the next person from having the whole conversation again.

### Never tidy up the past

**MEI:** Each one has a status, too. It's proposed, or it's accepted, or it's been replaced by a newer one.

And there's one rule that you mustn't break. Never edit a decision that's been accepted.

**CHALLENGER:** But what if we change our minds?

**MEI:** Then change your minds. Write a new one, that replaces the old one, and keep them both. It's not about being right the first time. It's about being able to see what you knew in March, and what you learned in May.

An auditor will thank you for that. And so will the new colleague, who starts in June and asks why.

## Part 5 (263 words, about 1.8 min)

### How a question travels

**MEI:** Now let's send a question on its journey. And nobody gets up from their chair.

An analyst finds the empty cells. She writes the question down. She adds the list. And then she does something important. She adds her own proposal. "I recommend unknown, because nobody has ever checked them."

That changes everything. Helen doesn't get a blank page. She gets something that she can say yes to. A question takes an hour. A good proposal takes a minute.

The register gives it to the steward, with a date. If it's routine, the steward decides. If it isn't, the steward prepares it for the owner. Somebody decides, it's written down, the changes are created, and the analyst gets a message.

**CHALLENGER:** And when nobody answers? Then we just go ahead, don't we?

**MEI:** No. Please don't. Silence isn't a yes.

I know that it's tempting. "I wrote that we'd do it if nobody objected by Friday." But the person was ill. Or the email was in the wrong folder. And then you've loaded something that nobody ever approved.

So if the date passes, the question goes up a level, by itself. It goes to the next short decision meeting. It's not rude. It's just how it works.

### Where does the date come from?

**MEI:** And take the date from your plan. Not from habit, and not "as soon as possible", because that means never.

If the question stops the next rehearsal, you need the answer before the extract. If it only touches a report, it can wait for a later round. And send the reminder before the date. Afterwards, it's a complaint.

## Part 6 (251 words, about 1.7 min)

### Look at the board

**MEI:** The register has all the details. But you also want to see the flow, so put it on a board, with six columns.

New. Triage, where the steward looks at it and says whether it stops the next load. Awaiting decision, with the date where everybody can see it. In correction. Ready to test again. And closed, when the check has passed, and the decision's linked to it.

One tip for triage. Look for the family. Ten questions often have one parent. Perhaps a list of codes is missing, and that's why ten people are asking. Link them together, take one decision, and ten cards leave the board at once.

### The meetings that survive

**MEI:** So do we still have meetings? A few. And they're short.

Every day, there's no meeting. Each steward looks at their own column, and clears it.

Every week, there's one short slot for each area. It's for the late ones, for the ones where people disagree, and for the risks to the next load. The register writes the agenda, and it goes out early. If you can settle something before the meeting, do it, and it disappears from the list.

And after each rehearsal, you look at the evidence together, and you decide, for each kind of data. Do we go on, or not?

When do you really need a room? When two owners disagree. When a decision touches several teams. When it's about going live. And when the comments go round and round. You know those. "As I said above."

## Part 7 (301 words, about 2.0 min)

### Correct it in one place

**MEI:** Some questions need more than an answer. Somebody has to repair the records. Which duplicate stays? What's the missing value?

You could send a spreadsheet around. For a few records, that works. For many, you'll lose track.

So use one shared place. A simple form, over one table, and each person sees their own rows. If it's small, Microsoft Lists is enough. If it's bigger, you can build a form with Power Apps over a database table. And if you have neither, a small web page on the same table will do.

Whatever you choose, three things have to be true. Every change remembers who, when, what it was before, what it is now, and why. When a row is approved, it's locked. And the checks run when you save, and again at the next load. So nobody can repair one mistake with another one.

### Ask Helen

**MEI:** And this week? Take the agenda of your next data meeting. Go through it, line by line, and write one name next to each point. The person who could decide it alone.

Then send that person the question. With the evidence, with your proposal, and with a date.

See how many lines are left when the meeting begins.

### Close

**MEI:** The article is on the SCAITECHS website, with the five roles, the six parts of a record, and the board.

And our twelve people? The next time that there was an empty cell, nobody booked a room. An analyst sent Helen three sentences and a list. Helen read it between two other things, and wrote, "Yes. Unknown."

That took her about a minute. The biscuits were a little disappointed.

**NARRATION:** Thanks for watching. Helen, the meeting and the numbers were invented. Decide with your own data owners who's allowed to approve what, and write it down before you start.
