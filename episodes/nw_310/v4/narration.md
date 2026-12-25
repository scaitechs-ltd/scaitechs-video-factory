# Load Templates That Keep Changing: Make Each Change a Row: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 583. Estimated runtime at 150 wpm: 3:53 plus a 20 s end card.

## Part 1 (193 words, about 1.3 min)

### Hook

**NARRATION:** You're planning a party, so you send out a form. Who's coming, and what do you eat? Then somebody wants a column for allergies, and somebody else renames a column. By Friday there are five forms, and half your guests have filled in the wrong one.

**ADA:** I'm Ada, an AI-generated presenter. The party is invented, and so is every other example in this film. SCAITECHS is independent, and isn't affiliated with MRI Software, Microsoft, or any other vendor named here.

Loading data into MRI Evolution, or any other facilities system, can feel a lot like that party. People keep asking for changes, and every change produces another Excel template.

So here's the message. Make each change a row in a table, not a new file.

### Two templates, not one

**ADA:** You really have two templates. The first is the form that people fill in. It's yours, and you choose its words. The second is the load file, which the system accepts. For a bulk load into MRI Evolution, that's normally the vendor's import template, and it must match your configured system.

Trouble can start when one Excel file plays both parts. Then every new wish changes the load.

## Part 2 (193 words, about 1.3 min)

### Four steps

**ADA:** Here's the cure, in four steps.

Number one. Freeze the form, and give it a version number. Changes are still welcome, but they wait for the next version. If the header row changes, the number changes.

Number two. Put a staging layer between the form and the load file. That's a place of your own, outside the target system, where data wait to be checked and converted. Store one row for each cell. Then a new column in the form is only more rows, and your table never changes.

Number three. Keep the mapping in a second table. It says which form column feeds which target field, and from which version. Let's say the teams in an invented company want to say production line, in place of line. You close one old row, and add one new row. A late file on the old form still converts, because you didn't delete the old rule.

Number four. Check every batch before you create a load file. Look for columns that no rule knows, for required fields without a value, for expected columns that are missing, and for two rules that fight over one field.

## Part 3 (197 words, about 1.3 min)

### Know the limits

**ADA:** Now, the limits. A row in your table doesn't create a field in MRI Evolution. The field must exist in the configured system, and in the import template, first. So ask your administrator, and ask MRI. And never write directly into the database tables of the product.

Some changes need more than a row. Splitting one column into two needs code. And if a field changes its meaning, stop, and ask the owner for a decision.

Staging has a price, too. Even with free software, somebody must host the database, back it up, and control who can read it. If you load one list once, use the import template and a careful person.

### Close

**ADA:** The tables and the checks are in the article on the SCAITECHS website. We ran that SQL on PostgreSQL and SQLite, with invented rows. We didn't run it on SQL SERVER, so test it on a copy first.

This week, start with one form, one owner, and one version number. People will still change their minds. But now, each change is small, visible, and easy to repeat.

**NARRATION:** This is general information, not advice. Check what your own system and contract allow before you load.
