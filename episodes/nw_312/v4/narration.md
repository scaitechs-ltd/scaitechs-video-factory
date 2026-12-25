# Change Control for Load Templates: This Load or the Next: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 547. Estimated runtime at 150 wpm: 3:39 plus a 20 s end card.

## Part 1 (123 words, about 0.8 min)

### Hook

**NARRATION:** The coach leaves at nine. You arrive at five past, with your suitcase and a very good reason. Nobody shouts, and nobody turns the coach around. You simply take the next one.

**ADA:** I'm Ada, an AI-generated presenter. The coach is invented, and so are all the examples in this film. SCAITECHS is independent, and isn't affiliated with any vendor named here.

Now think about loading data into a facilities system, such as MRI Evolution. The load is nearly ready, and somebody wants one more column. Do you argue? Do you say yes, and hope?

There's a calmer way, and it's one rule. A change that misses its cut-off date goes into the next load. It isn't refused. It just has a later date.

## Part 2 (196 words, about 1.3 min)

### Make the rule fair

**ADA:** For that to be fair, you need three things.

One. People know the dates in advance. Publish the next two or three loads, each with its cut-off dates. If I can see the next coach, I have less reason to stop this one.

Two. Small changes get more time than large ones. In our example, a small change closes three working days before the load, a medium one six, and a large one twelve. Those numbers are our starting point, not a standard, so change them to suit your team.

Three. One named person may grant an exception, in writing.

### Ask, size, decide

**ADA:** So, how does a request travel? It starts in one register. Ask for the need, not for a column. What can nobody do today? Sometimes the field already exists under another name, and the request ends right there.

Next, give the change a size, using the same points for everybody. A new list value, for one sender, is small. A new required column, needed from three senders, is medium. If loaded records must be corrected as well, it becomes large.

Then the owner of the data decides. The person who asks shouldn't approve the request alone.

## Part 3 (228 words, about 1.5 min)

### A test that can fail

**ADA:** Before the real load, run a test load, in a test system, on test data. Five perfect rows prove nothing. Take thirty to fifty, and put some wrong ones in on purpose. If the wrong rows get through, you've learned something in time.

And know the way back. Ask who makes the backup, and how long a restore takes.

### Two warnings

**ADA:** Two warnings. Never change the template without telling anyone, not even as a favour. In an invented story, somebody adds one friendly list value to the form. The target system doesn't know it, so the load rejects every row that uses it.

And if a late request is about safety, don't wait for any load. Follow your safety procedure at once. The data come afterwards.

### Close

**ADA:** There's a free workbook with the article on the SCAITECHS website. It holds the register, works out the cut-off dates, and counts the late requests. We tested it in LibreOffice, but not in Microsoft Excel, so try it on a copy first. Put in your own public holidays, and delete the example rows. The process needs no licence, but it does need people's time.

This week, publish your next two load dates, with their cut-off dates.

This load, or the next one. Either way, everybody knows the date.

**NARRATION:** This is general information, not advice. Adapt the dates and the sizes to your own work.
