# Maximo Health, Safety and Environment: How to Assess and Upgrade It Without Losing the Reasons: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1733. Estimated runtime at 150 wpm: 11:33 plus a 20 s end card.

## Part 1 (152 words, about 1.0 min)

### Hook

**NARRATION:** It's Friday, and a planner is tidying up. There's a work order on the screen. "Fit a second handrail." It's eleven months old. There's no priority, no comment, and nobody seems to remember who asked for it.

The planner has a mouse, a free half hour, and a button that says "Cancel".

What the screen doesn't say is that somebody fell there.

**ADA:** I'm Ada, an AI-generated presenter.

The planner, the handrail and all the figures are invented. This is general information, not advice, and the sources are in the article. It's a method for the IT side, and it isn't safety advice. Incidents, permits and investigations belong to the competent persons in your organisation, under the rules of your country. And if somebody's in danger, act first. The system can wait.

Today, we'll find out how a job loses its reason in an upgrade. We'll do it backwards, starting from the handrail.

## Part 2 (276 words, about 1.8 min)

### Three questions

**ADA:** After an accident, people ask three things. What happened? Why? And what did we change?

In Maximo, those are three records. The incident says what happened. The investigation says why. And the action says who will change something, and by when.

Each one is useful. But the proof is in the links. Without them, you have a drawer full of accidents, a drawer full of explanations, and a list of jobs. All of it's true, and none of it's connected.

Maximo Health, Safety and Environment is an IBM add-on for this work. Besides incidents and investigations, it covers the management of change, which means that somebody approves a modification before it's made. And it covers permits and isolations, for dangerous work.

### They don't grow old together

**CHALLENGER:** Old data is old data. Keep three years, archive the rest. We've always done it that way.

**ADA:** For meter readings, perhaps. Here, the records age at different speeds. A permit lives for hours, or days. A change can stay open for months. And somebody may need an investigation again after ten years, when almost nobody from that week still works there.

So one date for everything doesn't work. Whoever owns the records decides the period, with legal advice. The project team doesn't.

Great Britain has two public texts that show what to look for. There are the regulations on reporting injuries, diseases and dangerous occurrences, from twenty thirteen. Read regulation twelve with your safety lead. It's about records, and how long to keep them. And there's a workbook on investigating accidents, from the Health and Safety Executive. Compare its steps with your own form. Other countries have their own rules, so ask at home first.

## Part 3 (173 words, about 1.2 min)

### Follow the handrail back

**ADA:** Back to our planner. Let's look at the day after the upgrade, when everybody was happy.

The team counted. Forty incidents in the old system, forty in the new one. Fifteen investigations, and fifteen. Sixty actions, and sixty.

Three counts, three green ticks. Somebody brought cake.

Then the safety lead asked for two more numbers. Not the records this time. The links.

From incident to investigation: fifteen in the old system, fifteen in the new one. Good.

From investigation to action: sixty in the old system. In the new one, fifty-two.

So fifty-two actions still know why they exist. And eight don't. Fifty-two and eight make sixty, which is why the first count was so happy.

One of those eight is a handrail.

**CHALLENGER:** But the job's still there. Somebody will fit the handrail, reason or no reason.

**ADA:** Will they? A job with a reason says "a person fell here, and this is how we stop it happening again". A job without one says "handrail". On a busy Friday, guess which one gets cancelled.

## Part 4 (253 words, about 1.7 min)

### How a reason gets lost

**ADA:** It wasn't a bug, and nobody was careless.

Most teams had recorded their actions as tickets. One group had always used work orders instead. It suited them, and it worked. But the load of the links covered only the links between tickets. Nobody had told the project about the other habit.

The work orders arrived. The investigations arrived. The lines between them stayed behind.

So the team added work orders to the load, ran it again, and counted again. Sixty. Then the safety lead opened three chains on the screen, from the incident to the last action, and signed them.

### Count the lines, not the boxes

**ADA:** The article has three queries that you can use for this. They only read. They're written in plain SQL for DB2, ORACLE and SQL SERVER. But they've only been tried on small invented tables in SQLite, not on a real Maximo system. So try them on a copy, and confirm the names first.

The second one is my favourite. It lists the pairs. Which kind of record is linked to which other kind, and how often. Run it on both systems, and put the two lists side by side.

If a pair is missing on the new side, you've found your handrail.

One warning. Some links aren't in that table. They're ordinary fields inside a safety form. So ask your administrator which ones your forms use, and count those too.

And then stop counting, and read. Open one long investigation. Open one with photos and statements attached. And open one that isn't finished.

## Part 5 (210 words, about 1.4 min)

### The name on the form

**ADA:** Those records contain something that a pump doesn't have. A person.

An incident can name somebody who was hurt, and describe the injury. Now think about your test system. It's a copy. It has the same names in it, and often far more people can open it.

So mask the names. Or limit the copy to the few people who may already read the real record. Do that before the first tester signs in, not after.

Then test the opposite question. Not "can I open it?" but "who else can?" Sign in as an ordinary user, then as a manager, then as the safety lead. The injury details must be visible only to the people who need them. For once, "access denied" is a pass.

### Close it, or tidy it?

**CHALLENGER:** We've got hundreds of old actions. Can't we close them all before the move? It'd make the load much smaller.

**ADA:** It would. So would deleting the incidents.

Close an action when a person has checked the result. If the only reason is "it's old", then it isn't finished. It's only late.

For open changes, compare the approvals. Who approved, when, and what's still missing? And if a change is temporary, check that its end date came along. Temporary things are very good at becoming permanent.

## Part 6 (323 words, about 2.2 min)

### Whose permit is it?

**ADA:** Now a question for your next meeting. Do you own this product, or Maximo for Oil and Gas? Or both?

They overlap. IBM names operator logs for both. And both have something for permits. Even the database won't settle it, because IBM's documentation uses the same prefix for the two of them. So look at your contract, at the System Information window, and at the component list of the suite.

If you have both, make one test plan, with one owner. With two teams, each one believes that the other tested the difficult permit.

### What we could confirm

**ADA:** In December twenty twenty-six, IBM has a page about what's new in version nine point two of the product, and there are patches for it. Manage nine point two runs on Java 25, so custom classes have to be rebuilt and tested.

We couldn't confirm the oldest version that can move directly. Nor which classic screens have a new version. IBM does list a permit app for nine point two, but ask about the other mobile functions that you need.

And ask one more thing, in writing. Which kind of user does a person need, if all they do is report an incident? Everybody should be able to report a near miss. If the answer makes that expensive, you want to know now.

### A shorter form

**ADA:** You can bring everything as it is, or simplify the forms on the way. You can also move incidents to a separate safety system, or start clean and keep the old records for reading only.

If people say that the form is too long, simplifying is a good start. A short form with good answers beats a long one with "not applicable" in twenty boxes. Keep a table from the old codes to the new ones, or your trends will break. And let the safety lead decide.

If you start clean, move every open chain complete. All of it: the incident, the reason and the action.

## Part 7 (346 words, about 2.3 min)

### Accidents don't read the plan

**ADA:** Then comes the cutover. Maximo is closed for the weekend. Accidents haven't been informed.

So people need a second way to report. A phone number, and a paper form. Decide who answers the phone, and who types in the reports on Monday, with the true time of the event. Not the time of the typing. And if the law says that you have to tell an authority, that duty doesn't stop for an upgrade. Keep that route open too.

Try it once before the weekend. Ring the number. It may belong to somebody who left last year.

### When it goes quiet

**ADA:** After you go live, watch the near misses. If they fall in the first weeks, don't celebrate yet. Perhaps the site is safer. Or perhaps nobody can find the button.

And if people send photos of hazards in a chat, they're telling you something about the form.

AI can help you look. It can group similar near misses, or find incidents without an action. It mustn't decide the cause, or name a person at fault, or decide what an authority needs to know. And because injury details are sensitive, agree first which tool may read them.

### Start with three

**ADA:** On Monday, choose three closed incidents from last year. Follow each one, from the report to the last action, in the system that you have today.

If the chain is complete, write down the record numbers. Only the numbers, not the names. That's your first test case.

If a link is already missing, that isn't a problem of the upgrade. It's a job for this week. And do ask the other teams how they record an action. Somebody will say, "Well, we do it a bit differently." That's the sentence you're looking for.

### Close

**ADA:** The queries, the comparison of the choices and the checklist are in the article on the SCAITECHS website.

The handrail got fitted in the end. The planner looked at the screen, and this time it said why.

**NARRATION:** Thanks for watching. The people, the site and the figures were invented. For real incidents, follow your own procedures and your competent persons.
