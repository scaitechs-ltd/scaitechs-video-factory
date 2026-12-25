# Permits to Work as Records: Link Them, Close Them, Check Them: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M"; HSE = "H S E"; HSG250 = "H S G two fifty". Read at about 150 words a minute.

Spoken words: 1489. Estimated runtime at 150 wpm: 9:56 plus a 20 s end card.

## Part 1 (110 words, about 0.7 min)

### Hook

**NARRATION:** The job says, "Permit, four four seven one." Three months later, somebody asks three questions.

Was that permit valid when the engineer arrived? Was it ever handed back? And who else was working in that plant room?

The number on the job answers none of them.

**ADA:** I'm Ada, an AI-generated presenter.

This film is about data, not about safe work. Competent persons in your organisation decide which work needs a permit, what it must say, and who may issue it. No report in this film gives permission to start, continue or restart any work.

You'll learn what to record about each permit, and four checks that only read your data.

## Part 2 (266 words, about 1.8 min)

### A photo can't be searched

**ADA:** By a permit to work, we mean a signed authorisation for one hazardous task. Hot work, for example, or electrical isolation. It covers one place, for a limited time. The paper alone doesn't make a job safe.

Many teams scan it and attach it. That's good evidence, and poor data. Nobody can search a photo for the words "still open".

So keep the signed document, and store a few facts beside it. The article lists ten. They say which permit it is, and which job it belongs to. They say what type of work, and exactly where. They give the start and the end, with the date and the time. They name who issued it, and who accepted it. And they show when it was handed back.

This list is for searching, not for working. The Health and Safety Executive in Great Britain has its own list, in a guide called HSG two fifty. It was written for the petroleum and chemical industries, and HSE recommends it to others too. That one describes the permit form itself, with the hazards, the precautions and the signatures. Those stay on the signed document.

So never use the ten facts as a permit form. And let your safety lead choose the fields your system needs.

### The room with three names

**ADA:** The field that people get wrong is the area. One contractor types "Boiler house". Another types "B H one". A third types "Plant room two". It may all be the same room.

If everybody types freely, no search can see that two permits share it. So use the location list of your maintenance system.

## Part 3 (296 words, about 2.0 min)

### Keep the history

**ADA:** Work takes longer than planned. The easy way is to change the end time on the permit. Then the record says it was always valid until five o'clock, and the history is gone.

Never overwrite the end time. Follow your own permit procedure, and record an extension as a new row, with its own times and names. Link it to the first one.

And agree what "cancelled" means. In some places, it means the work never started. In HSG two fifty, it's the normal last step, after the hand-back, when the plant has been tested and is ready again. Those are opposite stories with the same name.

So keep every cancelled permit, with the reason and the time.

### Check one: was the visit covered?

**ADA:** Now the record can work for you. The first check compares visits with permits. Was each visit covered, from arrival to departure?

Our test data is invented, and we ran it in a small test database, not in any maintenance product. Five visits needed a permit.

Two were covered by one permit. One had no permit at that time. And two were only partly covered, so a person has to read them.

Look at those two. In the first, one permit ended at five to one, and the next began at one o'clock. A gap of five minutes, perhaps over lunch.

In the second, the permit ended at twelve. The engineer left at a quarter to one. That's forty-five minutes. Perhaps to pack the van. Perhaps to finish a weld.

To the computer, they look alike. Only a person can find out.

**CHALLENGER:** So the second engineer broke the rules?

**ADA:** We don't know that. "On site" isn't the same as "working". People arrive, wait, talk and leave. A finding is a question for the permit issuer. It's never proof.

## Part 4 (266 words, about 1.8 min)

### What the check can't see

**ADA:** This check has blind spots, and you need to know them.

It leaves out a visit with no departure time, so give those visits a list of their own. And it believes the mark that says, "This job needs a permit." If nobody set that mark, the check stays silent. For this check, end a suspended permit at the time of suspension. Ask your safety lead to read a sample of the unmarked jobs.

### Check two: never handed back

**ADA:** A permit that nobody handed back leaves a doubt. Is the area safe to use again? Is the alarm still isolated? Are the locks still on?

This list belongs on somebody's screen every day. The worst case is a job that's finished and paid, while its permit is still open. If your system allows it, stop the closure until the hand-back time is filled.

Suspended permits belong here too. HSG two fifty treats them as live until they're cancelled, because isolations may still be in place.

Here's an invented list of twenty-four open permits. Fifteen were handed back on paper, and nobody typed it. In five, the work stopped and never resumed. Three were extended without a new row.

And one, nobody could explain.

Fifteen are office work. That last one needs a visit today. So don't measure this list only by its length.

**CHALLENGER:** Why not set a target of zero open permits?

**ADA:** Because you'd get zero. People would type a hand-back time that nobody saw. Ask for a true time and a reason instead. And if twenty hand-backs are typed in one minute on a Friday afternoon, ask a friendly question.

## Part 5 (272 words, about 1.8 min)

### Check three: two permits, one place

**ADA:** One team isolates a panel. Another team, from another company, plans hot work in the same room, on the same morning. Each permit is correct alone. The risk is in the combination.

So the third check looks for two permits in one area, at overlapping times, with no link between them. In our test, it found exactly that pair.

Run it on tomorrow's permits, not only on last month's. Then it can help the issuer notice a conflict before anyone travels.

Now a very important limit. An empty result does not mean that the area is safe.

The check doesn't see the room next door, the floor below, or a shared pipe. It misses a permit with no area or no end time. It also misses a permit that has run out, but was never handed back, so read the two lists together.

And work that needs no permit isn't here at all. It can still be a danger to the permit work beside it. The issuer's knowledge of the building remains the real control.

### Check four: the same name twice

**ADA:** The fourth check is one line long. It lists permits where the same person issued and accepted.

HSG two fifty is clear on this. Nobody should issue a permit to themselves. Send each line to the safety lead.

Use a personnel number if you can. "J Smith" and "John Smith" don't match, so an empty list would prove nothing.

And give each list a reader and a rhythm. For example, the permit issuer reads the open permits every day, before the shift ends. Your safety lead decides. The lists don't replace a visit to the work place.

## Part 6 (146 words, about 1.0 min)

### Paper, contractors and bad days

**ADA:** Paper permits are fine. Type the facts on the day, and attach a photo of both sides. Take it after the hand-back, when the last signature is there.

If a contractor brings their own form, agree in advance whose permit applies in your building. Keep a copy in your own system.

And plan for the day when the system is down. People at the work place must be able to see the valid permit without a login or a signal. HSG two fifty expects an electronic system to print permits for display at the job, and to have a back-up. It must also prevent issue without a visit to the site. Read that section with your safety lead before you replace paper.

A permit also names people, so limit who can open the scans. And let your own retention rules decide how long you keep them.

## Part 7 (133 words, about 0.9 min)

### Tomorrow morning

**ADA:** Tomorrow morning, begin with one site and one month. Ask the safety lead which jobs should have had a permit. Find those permits, on paper or not, and type the facts into a table.

Then run the checks, and read each finding with the person who issued the permit.

If you find something that could be dangerous now, stop reading data. Phone the responsible person. The table can wait.

### Close

**ADA:** Most first findings will probably be gaps in the records. Correct the way they're made, not the old rows.

The queries and the full list of facts are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The jobs, permits and visits were invented. Your own procedure and your competent persons decide. Test every check on your own data and your own release.
