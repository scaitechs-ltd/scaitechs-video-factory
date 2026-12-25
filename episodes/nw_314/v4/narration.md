# Ten Percent of the Code, Most of the Work: Sizing a PL/SQL Move: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: none. Pronunciation: SCAITECHS = "Sky Tecks"; ORACLE read as a word ("Oracle"); AWS = "A W S"; RDS = "R D S"; ora2pg said "ora two P G". Read at about 150 words a minute.

Spoken words: 557. Estimated runtime at 150 wpm: 3:43 plus a 20 s end card.

## Part 1 (86 words, about 0.6 min)

### Hook

**NARRATION:** Ten walls need painting. Nine are small. The tenth is a stairwell, three floors high. Would you time one small wall, multiply by ten, and promise a date? Code estimates are sometimes made just like that.

**ADA:** I'm Ada, an AI-generated presenter. The walls, and all the numbers in this film, are invented. SCAITECHS is independent, and isn't affiliated with ORACLE or any other vendor.

Here's the message. Before you move PL/SQL, the code inside an ORACLE database, sort it by difficulty. Never size it by average.

## Part 2 (239 words, about 1.6 min)

### Count first

**ADA:** Start with a count. The database keeps a list of its own contents, called the data dictionary. In the article there's a script that reads this list. It shows how much code you have, which features need a decision, and which jobs, links and files hang on the code.

But please hear this first. The script has never been run on an ORACLE server. We checked its grammar, and we tried a translated version in another engine, on a small invented dictionary. So let a database administrator read the file, and run it on a copy first.

It contains only read statements, and it reads no application rows. Give it the least rights that work, not an administrator account. And treat the result file as confidential.

One more warning. An empty section isn't proof of zero. If the account can't see some code, that code is simply missing, sometimes without any error.

### Three classes

**ADA:** Now sort the code. Simple units read or write a few tables. Medium units have several cursors, error handling, or one feature that must change. Hard units need a new design, build their own SQL, or are very long.

Take an invented estate, moving to another engine. After retiring what nobody needs, nine hundred units are left. Only ninety of them are hard. That's ten percent of the units. Yet those ninety take fifty-seven percent of the hours.

There's your stairwell. An average would have hidden it.

## Part 3 (232 words, about 1.5 min)

### Then measure

**ADA:** The hours are still guesses, so test them. Take twenty-five real units: ten simple, ten medium and five hard. Convert them, test them, and write down the real hours. And choose the five hard ones yourself. If the team picks them, it may pick the pleasant ones.

In our invented example, the plan said about four thousand four hundred hours. With the pilot's figures, it became nearly five thousand four hundred. That's not good news, but it's much better to hear it after three weeks than after six months.

If you're staying on ORACLE, use the same method with other numbers. Most units don't change, so count only the ones that a feature forces you to touch. The tests stay.

### Limits

**ADA:** A count can't tell you everything. It doesn't know which code is still used, because a report outside the database may call it. So never retire a unit only because the script shows no reference to it. It doesn't know how fast the code must be, or what your licences allow. For those answers, ask people, and measure.

### Close

**ADA:** The script and a workbook are in the article on the SCAITECHS website. They cost nothing to download, but do plan time for the people who'll use them.

Find the stairwell before you promise the date.

**NARRATION:** This is general information, not advice. Check the script and your own figures before you rely on them.
