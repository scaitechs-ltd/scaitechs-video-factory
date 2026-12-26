# AI in Reports and Power BI: The Basics: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; BI = "B I"; DAX reads as a word; Q&A = "Q and A". Read at about 150 words a minute.

Spoken words: 1426. Estimated runtime at 150 wpm: 9:30 plus a 20 s end card.

## Part 1 (109 words, about 0.7 min)
### Hook

**NARRATION:** The monthly summary says that repairs are faster than the month before. It's friendly, it's fluent, and it leaves out forty jobs.

Those forty were still open. They had no repair time yet, so nobody counted them. The average looked better than the work.

**MEI:** I'm Mei, an AI-generated presenter.

After ten minutes, you'll be able to check an AI summary in four steps. You'll know where a wrong sentence can begin. And you'll have two good questions for your Power BI administrator.

The stories and their figures are invented. The product facts come from Microsoft's own pages. We read those in December 2026, and we didn't test the features.

## Part 2 (219 words, about 1.5 min)
### A building with three floors

**MEI:** A report turns data into tables, charts and totals that people can use. Power BI is Microsoft's tool for making them.

Think of a building with three floors. On the top floor is the page. That's where the charts and the text live, and where the visitors go.

On the ground floor is the data. For example, thousands of work orders in a database.

And between them is a floor that visitors rarely see. Microsoft calls it the semantic model. "Semantic" just means "about meaning". It holds the tables, their connections, and the rules for each total.

Here, somebody decides what "late" means. Late against the promised date? Or late against the date after three phone calls? Somebody has to choose.

A calculation stored on this floor is called a measure. It's written in a formula language called DAX.

### Good English, wrong meaning

**MEI:** Now put AI into the building. It usually works on top, and it depends on every floor below.

So if "late" is badly defined in the middle, the AI doesn't repair it. It repeats the mistake, in very good English.

**CHALLENGER:** So when the summary is wrong, it isn't always the AI's fault?

**MEI:** Exactly. Sometimes the AI makes the mistake. Sometimes it only reads our own mistake aloud, with confidence. That's why you check the sentence, and the floor beneath it.

## Part 3 (269 words, about 1.8 min)
### What Microsoft describes

**MEI:** Microsoft's AI helper in Power BI is called Copilot. Here are three things that Microsoft describes.

First, there's a pane beside the report. You ask a question, and it answers about the report that's open. Microsoft lists it as generally available. That means it's been released for normal use.

Second, there's the narrative visual. It writes a text summary of pages or charts. Our advice: read it before you share it.

Third, there's help with DAX. Copilot can suggest queries and descriptions. Microsoft itself says to review the result.

You'll also meet the word "preview". A preview is a feature that's still being tried out. So we wouldn't build our most important monthly report on one without a second plan.

### Two old doors

**MEI:** Two tools are on their way out. One is Q&A, the box where you type a question about your data. The other is standalone Copilot, a separate full screen that searches across many reports.

That's as we read it in December 2026. The dates are close, so check Microsoft's current page. Copilot inside reports stays.

Older courses and videos may still show both tools. So if your screen doesn't match the video, you may not have done anything wrong.

### Who can use it

**MEI:** Next, the licence. Copilot inside reports needs paid company capacity. Capacity is computing power that the company rents. Microsoft names Fabric F2 or higher, or Premium P1 or higher.

**CHALLENGER:** We all have Pro licences. Isn't that enough?

**MEI:** Not for Copilot inside reports. A Pro licence alone isn't enough, and use is charged. The administrator's settings must allow it as well. So ask about licence and cost before you plan anything.

## Part 4 (226 words, about 1.5 min)
### Where does seventy come from?

**MEI:** Back to the sentences. Here's one that looks perfect. "On average, seventy per cent of jobs were on time."

Let's find that seventy. There are two sites in the table. One shows ninety per cent, the other shows fifty. Halfway between them is seventy. So far, so tidy.

Now add the column that the sentence forgot. How many jobs?

The ninety per cent site had ten jobs. Nine were on time. The fifty per cent site had ninety jobs. Forty-five were on time.

So count all the jobs together. Nine plus forty-five makes fifty-four. Out of a hundred. The right answer is fifty-four per cent, not seventy.

**CHALLENGER:** People make that mistake without any AI. I've done it myself.

**MEI:** So have many of us. But in your own spreadsheet, you still see the table. An AI sentence looks finished. And when something looks finished, nobody opens the table.

### The reason that nobody measured

**MEI:** The second trap is the word "because".

A chart shows that late jobs increased in March. That's a fact, and you can point to it. Then the summary adds, "because of staff shortages".

Look at the chart again. Where are the staff? They aren't in it. The chart can show that something happened. It can't show why.

Perhaps the reason is even true. But ask where it comes from. If the answer is "it sounded likely", take it out.

## Part 5 (225 words, about 1.5 min)
### Four checks

**MEI:** So treat the text like a number. Here's the checklist, and it fits on a small card.

One. Find each number in a chart or a table. Put your finger on it. If there's no place to point, the number doesn't go out.

Two. Check the filter. Which dates are included, and which sites?

Three. Question the reason. Is it in the data, or only guessed? This is the check to take slowly, because guessed reasons are easy to believe.

Four. A named person reads the text before it's sent. Not "the team". A name.

### The chart moves, the text waits

**MEI:** Check two has a special trap in Power BI. Imagine that a reader opens your report and changes the month from October to November.

The chart moves. The narrative text doesn't change by itself. Microsoft's page says that the reader can press a refresh button for a new summary. Until then, the chart can talk about November, while the text still talks about October.

**CHALLENGER:** And who tells the reader that?

**MEI:** You do. One short line beside the text could be enough. "Changed the month? Press refresh."

### The forty jobs

**MEI:** And what about those forty open jobs from the beginning?

The analyst didn't throw the summary away. He put the number of open jobs beside the average. He added one line about what's counted. And now he reads every summary next to the table.

## Part 6 (267 words, about 1.8 min)
### Tidy the middle floor

**MEI:** You can also help the AI before it writes. Microsoft says that Copilot can misread data that nobody has prepared.

It offers tools for this, called "Prep data for AI". The page that we read still marks them as a preview. The owner of the model can choose which fields Copilot should use. The owner can write instructions, and link typical questions to a chosen chart.

**CHALLENGER:** So with good preparation, we can skip the checks?

**MEI:** No. Microsoft says that these tools can't make sure the same question always brings the same answer. So in our view, they help, but they don't replace a check.

Our own advice is to use good names too. They help people as well as machines. A field called "DT, CLS, two" is a riddle. "Date job closed" is an answer.

But don't rename fields in a shared model alone. Other reports may use the old name, and stop working. Talk to their owners first.

### Before you paste

**MEI:** One more thing, and it comes before everything else. Permission.

A report can hold names, salaries or client costs. So don't copy it into a public AI tool, or into any tool that your company hasn't approved.

If a report shows jobs for each technician, it holds information about people. In the United Kingdom, UK GDPR and the Data Protection Act 2018 then apply. Accuracy is one of the principles.

In the European Union, the EU GDPR applies separately. And under the AI Act, tools that judge staff performance can be high-risk. Most duties for high-risk tools start on 2 December 2027. In other countries, the rules differ.

## Part 7 (111 words, about 0.7 min)
### Tomorrow morning

**MEI:** Tomorrow morning, take one report that you already send to people. Choose one sentence in it, and find its number.

If it's an average of percentages, ask how many jobs are behind it.

Then write to your administrator with two questions. Is Copilot switched on? And do we still use Q&A anywhere?

### Close

**MEI:** A good summary saves time. A checked summary also saves you an awkward meeting.

**NARRATION:** Thanks for watching. The sites, the jobs and the monthly summary were invented. This is general information, not legal advice. Products, licences and rules change, so check the current pages. The four checks and all the sources are with the article on the SCAITECHS website.
