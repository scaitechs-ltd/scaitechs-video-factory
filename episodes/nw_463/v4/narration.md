# One Export, Many Sites: Split a File Without Losing a Row: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; "csv" = "C S V". Read at about 150 words a minute.

Spoken words: 1445. Estimated runtime at 150 wpm: 9:38 plus a 20 s end card.

## Part 1 (96 words, about 0.6 min)

### Hook

**NARRATION:** One export, two thousand four hundred jobs, three sites. You split it by hand, and send each site its own file. Everybody's happy.

But forty-one jobs had no site at all. They're in nobody's file. And nobody noticed, because a missing row doesn't ring a bell.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The jobs and sites are invented.

You'll learn how a small Python script can split one file by site, and then prove that no row was lost, doubled or sent to the wrong place.

## Part 2 (237 words, about 1.6 min)

### Mistakes without a message

**ADA:** Filter, copy, paste, save. For three sites, it takes ten minutes. For forty sites, it takes a morning, and by the end, nobody checks the result.

The usual mistakes are silent. A filter leaves out the blank cells. A paste covers the end of the one before.

Or this month's files get mixed with last month's.

Or a file goes to one site with a few rows from another. That's more than untidy, because those rows may contain names, prices or access notes.

### What the script does

**ADA:** The script is in the article. It uses only what comes with Python, and it never changes the source file.

You tell it four things. The file, the column to split by, a column with amounts, and the name of a new folder.

It writes one file for each site. Rows without a site get a file of their own. Every value stays as text, so a code keeps its zeros at the front.

Why must the folder be new? Here's an invented case. A closed site received a job list, although it had no jobs that month. The files had always been written into the same folder, and the file from the month before was still there.

Nobody had made a mistake that day. The mistake was a month old, and it was waiting in the folder.

So now, each run needs a new folder. If the folder already exists, the script stops.

## Part 3 (307 words, about 2.0 min)

### Read the control file first

**ADA:** At the end, the script writes a control file. It has one line for each new file, with the number of rows and the total cost. Read it before you open anything else. It's one small page, and it answers the question that a split by hand never answers. Where did every row go?

In our example, North Depot has one thousand two hundred and sixteen rows. Mill Lane has six hundred and ninety-six. Harbour House has four hundred and forty-seven. And forty-one have no site.

Add them up, and you get two thousand four hundred. No row is missing.

Those forty-one are the most valuable line in the file. In a split by hand, they'd simply be gone, with more than four thousand eight hundred of cost. Send that file to the person who can fill in the site.

Then compare the total with the system that made the export, and not only with the export. If the system shows two thousand four hundred and fifty-five jobs for the same filter, the file was already incomplete before you touched it.

### Why the lines don't match

**CHALLENGER:** I counted the lines in the file, and I get three thousand and ten. Did we lose some jobs?

**ADA:** No. That file has one header and two thousand four hundred jobs. The other six hundred and nine lines are inside the jobs.

Some descriptions contain a line break. "Door stuck" is on one line, and "Call before arrival" is on the next. It's one job on two lines.

A proper reader understands that, because the text stands between quotes. A tool that cuts a file every thousand lines doesn't. It can cut a job in half, with the problem in one file and the instruction in another. So never split this kind of file by the number of lines, and don't count it that way either.

## Part 4 (257 words, about 1.7 min)

### A proof, not a feeling

**ADA:** A total that agrees is good. But it isn't a proof, because two mistakes can cancel each other. One row lost and one row doubled, and the count still looks right. A row can also sit in the wrong file, and the total doesn't change at all.

So the script does something that people rarely do. It opens the new files again, from the disk, and checks its own work.

First, does each file have the same header as the source, and rows from one site only?

Then it compares every row with the source. It also remembers how often each row appears. If the source holds the same row twice, the new files must hold it twice as well.

That comparison is the important step. It doesn't look only at totals. It looks at each row, and asks whether it arrived, and arrived the right number of times.

Only when all of that agrees does it write the control file. It's always the last step. So you get a rule that's easy to remember. No control file, no sending.

If a check fails, or an amount can't be read as a number, the script stops before that point. An amount with a comma for the thousands is enough. Delete the unfinished folder before you run it again.

And one detail for the careful people. The script adds money as exact decimals. With ordinary computer numbers, a tenth plus two tenths isn't exactly three tenths. A total could differ by a tiny part, for no real reason.

## Part 5 (178 words, about 1.2 min)

### Names that can't be files

**ADA:** Site names have their own surprises. Our Mill Lane is really called "Mill Lane four, slash, six". Windows doesn't allow a slash in a file name.

So the script keeps plain letters and digits, and replaces everything else with an underscore.

Now imagine two sites in the list. One is "North Depot", and the other is "North Depot" with the first word in capitals. On Windows, both would give the same file, and the second would replace the first. So the script stops, and shows you both names.

That's also a question about your data. Is it one site with two spellings, or two different sites? The script can't know. A person decides, and corrects the source. Then next month, the question doesn't come back.

One warning for names in other alphabets. With this simple rule, they lose all their letters. One such site would get the file for blank names, as if it had no name. Two of them would stop the run. For lists like that, split by the site code, and not by the name.

## Part 6 (212 words, about 1.4 min)

### Before you press send

**ADA:** The rows are right. Are you ready to send?

**CHALLENGER:** The script has proved it. What else is there to check?

**ADA:** The script splits rows. It doesn't remove columns. If a contractor shouldn't see the cost, leave that column out of the export, or remove it from the source file before the split.

The same goes for names. Think about what each reader really needs, and take out the rest.

Then check the person. Compare your address list with your site list, one line at a time. The script knows where each row belongs. It doesn't know who reads the mailbox at each site. A perfect file, sent to the wrong site, is still a leak.

Open one file, and read its site column. And put the date of the export in your message, so the reader knows how old the data is.

If the receiver uses Excel, tell them to import the file, and to set the code columns to text. A double click can change a code, and remove the zeros at the front. Your file is right, but their screen isn't.

The script keeps the file in memory, which is fine for the usual export. For many millions of rows, use a database, and write one query for each site.

## Part 7 (158 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, take the last export that you split by hand. Count the jobs in the source, and then add up the jobs in the files that you sent.

If the two numbers differ, look for the rows with a blank site first.

If they agree, open one file, and check that it holds one site only. Then you've tested two of the three things that matter.

Write down how long the split took you, too. If it was a morning, you already have a good reason to try the script.

### Close

**ADA:** And the third? Every row, compared with the source. That's the part to leave to the script.

It's in the article on the SCAITECHS website, with the full example and the checks before sending.

**NARRATION:** Thanks for watching. The jobs, sites and costs were invented, and the script ran on Python three point one three. Try it on a copy of your own export before you send anything.
