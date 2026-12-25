# Why Does the PDF Have Blank Pages? Page Layout for Paginated Reports: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; PDF = "P D F"; RDL = "R D L"; SQL = "sequel"; A4 = "A four"; BIRT = "birt"; XML = "X M L". Read at about 150 words a minute.

Spoken words: 1482. Estimated runtime at 150 wpm: 9:53 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** The monthly pack should have twelve pages. It arrives with twenty-four, and every second page is white.

The cause is four millimetres.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information about paginated reports in Power BI, and in SQL Server Reporting Services. The sources are in the article, and they were checked in December 2026.

You'll learn the one sum that explains most blank pages. You'll also learn how to repeat your headings, how to number the pages for each site, and how to check a whole folder of reports at once.

## Part 2 (291 words, about 1.9 min)

### Two lives

**MEI:** A paginated report has two lives. On the screen, it's drawn like a web page. It can be as wide and as long as it likes.

In a PDF, it has to fit on paper. The paper fixes the width. The margins take their space. And whatever doesn't fit gets a page of its own.

So a report can look perfect in the browser, and still break in the PDF. Nobody lied to you. You looked at the wrong life.

### The width sum

**MEI:** The rule in Microsoft's guidance is short. The width of the body must not be larger than the width of the page, minus the left and right margins.

Let's do it for our invented pack. An A four page in portrait is twenty-one centimetres wide. Two margins of one and a half centimetres take three. That leaves eighteen for the body.

But the body is eighteen point four. So the last four millimetres go to a second page. It doesn't matter that they're empty. Every page gets an empty partner, and twelve pages become twenty-four.

In landscape, the same margins leave twenty-six point seven centimetres.

**CHALLENGER:** But nobody made the report wider. How did it grow?

**MEI:** Quietly. When you add a column, or move a text box, the designer makes the body wider. When you delete that column, the body doesn't become narrow again. It keeps the space, like a suitcase after a holiday.

So after each change, look at the Width of the body in the Properties pane. It takes ten seconds.

And check the paper size of old reports. The default page is the American letter size. It's a little wider than A four, but shorter. A report that was never set to A four can print badly in Europe.

## Part 3 (302 words, about 2.0 min)

### Four other causes

**MEI:** Suppose the width is right, and the blank pages are still there. Then there are four other causes, and it's worth checking them in order.

Look at the bottom of the body first. The white area below your last table counts as content. Drag the bottom edge up until it touches the table.

Then look for a page break after the last item. It can hide on the table, on the group, or on a rectangle. A break after the end gives you a page of nothing.

Next is a report property with a very long name. Consume Container Whitespace. It removes unused space to the right of the content, and below it. Look at its value first, because it can differ between reports. If it's on and the problem stays, Microsoft suggests that you try switching it off. In an older Reporting Services report, it can be off. Then try switching it on.

And if only the paper copy is wrong, walk to the printer. Compare the paper in the tray with the page size of the report.

### One script for the whole folder

**MEI:** You may have fifty of these reports. You don't want to open fifty Properties panes.

The report file is called an RDL file, and inside, it's just text. So a script can do the sum for you. The article has one in Python. It reads every file in a folder, changes nothing, and tells you which bodies are too wide.

It was tried on five small invented files, not on real reports. Three of them were too wide.

It has limits. If a margin is missing, the script counts it as zero, so check that file by hand. It doesn't look at newsletter columns, or at tables that grow while the report runs. So use it to find suspects. Then open the PDF.

## Part 4 (244 words, about 1.6 min)

### What was column four?

**MEI:** Now turn to page seven of a job list. Nobody remembers what the fourth column means.

You'd expect a simple box: repeat the headings on each page. There is one. But it belongs to tables with a column group. In a simple table, the heading is an ordinary fixed row. You can tick that box, and it won't help you.

The real setting is one level deeper. In the Grouping pane, open the small arrow and choose Advanced Mode. Under Row Groups, select the first line called Static. That's your heading row.

Then set two properties. Repeat On New Page becomes True. Keep With Group becomes After. Now run the report, choose Print Layout, and look at page two.

### A set of pages for each site

**MEI:** If the pack covers several sites, give each site its own pages. And here's the important part. You set this on the site group, not on the table.

Three properties do the work. A page break between each instance of the group, so every site starts on a fresh page. A reset of the page number, so every site starts at one. And a page name, which takes the name of the site.

Now your footer can say, "Site North, page two of five." After the reset, the total counts only the pages of that site. If you also want the position in the whole pack, there are separate fields for that. All of these fields work only in the page header and the footer.

## Part 5 (281 words, about 1.9 min)

### The free gift in Excel

**MEI:** There's a second benefit, and it costs nothing.

When somebody exports the pack to Excel, each page break becomes a worksheet. And the page name becomes the name of its tab. So one setting on one group gives you a tidy PDF, and a workbook with one tab for each site.

The PDF gains something too. You can send one site's pages alone, and they carry their own numbers. Nobody at that site has to wonder why their report begins on page thirty-one.

But don't forget the page name. Without it, the tabs in Excel don't say which site they show. You'll get a call about that.

### The site that disappeared

**MEI:** Now think about the person who receives this file. They can't click anything. They can't ask the report a question. They have only what you printed.

So on every page, show when the report was made, which period it covers, and which filters were chosen. Pages get separated, on desks and in email.

Then comes a more serious problem. Imagine a site with no jobs this month. It has no rows. So it has no group. So it simply isn't in the pack.

**CHALLENGER:** Isn't that correct? There was nothing to show.

**MEI:** It's correct for the computer. But the reader can't tell "no jobs" from "we forgot you". Those are very different messages.

So start the query from the list of sites, not from the list of jobs. Or print all the sites on the first page, with their counts. Then a zero is an answer.

Leave room for real life, too. Test with your longest site name, and your longest job description. One row that grows to four lines can change the page count.

## Part 6 (137 words, about 0.9 min)

### Large files and screen readers

**MEI:** Two last points about delivery.

In the Power BI service, a paginated report sent by subscription can have an attachment of up to twenty-five megabytes. Photos get you there quickly. For larger files, Microsoft documents delivery to OneDrive or SharePoint. That's for workspaces on a Premium or equivalent Fabric capacity.

And some of your readers may use a screen reader. The normal PDF export has no tags for it. The Power BI service can export a paginated report as an accessible PDF instead.

But that isn't magic. Set the heading rows and the alternative text in the design first. Then check the result. Microsoft itself says that the format doesn't fully meet the accessibility standard for PDF.

And before every release, somebody opens one real PDF. Print Layout is a good simulation. It's still only a simulation.

## Part 7 (134 words, about 0.9 min)

### Tomorrow morning

**MEI:** Tomorrow morning, take the report that annoys people most. Open it in the designer, and read three numbers: the page width, the margins, and the width of the body.

Do the sum. If the body is too wide, make it narrower, and export the PDF again. You may repair a year of complaints before your coffee gets cold.

Then turn to page two, and see if the headings are there.

### Close

**MEI:** A report isn't finished when it looks right on your screen. It's finished when it looks right in somebody else's hands.

The script, the settings and the checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The site pack and the test files were invented. Check every setting in your own reports, on your own version, before you send them out.
