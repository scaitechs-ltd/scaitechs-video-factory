---
title: AI in Reports and Power BI: The Basics
lead: AI can now write a summary under your charts and answer questions about your numbers. This article explains what Power BI offers in December 2026, what is about to disappear, and how to check a sentence that sounds right but does not match the data.
theme: other
updated: 24 December 2026
photo: plant
---
## A Report Has Three Floors

A **report** turns data into tables, charts and totals that people can use. **Power BI** is Microsoft's tool for making them. Think of a building with three floors.

:::fig stack
{"title":"Three Floors of a Report","alt":"Three layers from top to bottom. The top floor is the page, with charts and text that people see. The middle floor is the semantic model: the tables, their connections and the rules for each total. The ground floor is the data, for example work orders in a database. An AI answer depends on all three floors.","layers":[["chart-column","**The page:** charts and text","blue"],["boxes","**The model:** meanings and rules","teal"],["database","**The data:** records in tables","navy"]],"out":["message-circle","AI answer","Only as good as the floors below"]}
:::

Microsoft calls the middle floor the **semantic model**. "Semantic" means "about meaning". It is where somebody decides what "late" or "cost" means. A calculation stored there is a **measure**, written in a formula language called **DAX**.

AI usually works on top. If "late" is badly defined in the middle, the AI repeats the mistake in good English.

## What Power BI Offers in December 2026

Microsoft's AI helper in Power BI is called **Copilot**. We read Microsoft's own pages in December 2026. We did not test the features, and they change often.

:::fig matrix
{"title":"Copilot in Power BI: What Microsoft Describes","alt":"A table with four features from Microsoft's pages, read in December 2026. Copilot pane beside a report: answers questions about the open report; generally available. Narrative visual: writes a text summary of pages or charts; read it before you share it. Copilot help with DAX: suggests queries and descriptions; Microsoft says to review the result. Standalone Copilot, a full screen that searches across reports: a preview that Microsoft plans to end on 15 January 2027.","heads":["What it does","What to know"],"rows":[{"icon":"message-circle","label":"Copilot pane","color":"blue","cells":["Answers about the open report","Generally available"]},{"icon":"file-text","label":"Narrative visual","color":"teal","cells":["Writes a summary of pages or charts","Read it before you share it"]},{"icon":"code","label":"Help with DAX","color":"purple","cells":["Suggests queries and descriptions","Review before you use it"]},{"icon":"hourglass","label":"Standalone Copilot","color":"coral","cells":["Searches across many reports","Planned end: 15 January 2027"]}],"note":"Source: Microsoft Learn, pages read in December 2026. Not tested by us."}
:::

**Preview** means that a feature is still being tried out. **Generally available** means that the supplier has released it for normal use.

### Two Things Are Leaving

- **Standalone Copilot**, a separate full screen that is still a preview, and the version inside workspace apps are being retired. Microsoft gives 15 January 2027 as the last date. Since 8 December 2026 the standalone screen is off by default, but an administrator can switch it on again until then. Copilot inside reports stays.
- **Q&A**, the older box where you type a question about your data, is due to end in December 2026. Microsoft lists this in its update of January 2026. We did not find an exact day, or a page that says it has already happened. Some of Microsoft's own help pages still ask for the Q&A setting. Check your reports for Q&A boxes.

The planned replacement for the standalone screen is **Microsoft Copilot in Power BI and Fabric**, a preview. Older courses and videos may still show the old tools.

### It Is Not in Every Licence

Copilot inside reports needs paid company capacity: Microsoft names Fabric F2 or higher, or Premium P1 or higher. Capacity is computing power that the company rents. A Pro licence alone is not enough, and use is charged.

The new Microsoft Copilot preview is different. Microsoft says that it works without this capacity, but the user's Copilot licence decides what it can do. For both, the administrator's settings must allow it. Ask your administrator about licence and cost before you plan anything.

## A Sentence Can Be Wrong When Every Chart Is Right

This example is invented. Two sites report how many jobs were finished on time.

| Site | Jobs | On time | Share |
|---|---|---|---|
| Site A | 10 | 9 | 90% |
| Site B | 90 | 45 | 50% |

An AI tool could write: "On average, 70% of jobs were on time." It took 90 and 50 and found the middle. But Site B has nine times as many jobs. Together, 54 of 100 jobs were on time. The right answer is **54%**.

:::fig bars
{"title":"Average of Two Percentages, or All Jobs?","alt":"Two bars with invented data. The average of the two site percentages gives 70 per cent, which is misleading. Counting all 100 jobs gives 54 per cent, which is the right share of jobs finished on time.","items":[["Average of two sites",70,"70%",true],["All 100 jobs",54,"54%"]],"why":"The small site counts as much as the big one","note":"Invented data. We checked both results with a query."}
:::

People make this mistake too. The difference is that an AI sentence looks finished, so nobody opens the table.

There is a second trap: **the reason**. A chart can show that late jobs increased in March. It cannot show why. If a summary says "because of staff shortages", ask where that comes from.

## Prepare the Model Before You Blame the AI

Microsoft writes that Copilot can misread data that nobody has prepared. Its tools for this are called "Prep data for AI", and the page we read still marks them as a preview. They let the owner of the model choose which fields Copilot should use, write instructions, and link typical questions to a chosen chart.

Microsoft also says that these tools cannot make sure that the same question always brings the same answer. So they help, but they do not replace a check.

Good names help every reader, human or machine. "Date job closed" is better than "DT_CLS_2". Do not rename fields in a shared model alone: other reports may use the old name and stop working.

## Check the Text Like a Number

:::fig steps
{"title":"Four Checks for an AI Summary","alt":"Four steps. Find the number: point to the chart or table where it is. Check the filter: which dates and sites are included. Question the reason: is the cause in the data or only guessed. Sign it: a named person reads the text before it is sent. The third step is highlighted, because guessed reasons are easy to believe.","items":[["search","Find each number in a chart"],["filter","Check dates and sites"],["message-circle-question-mark","Is the reason in the data?"],["user","A named person reads it"]],"hot":2,"hotlabel":"Easy to believe","cols":4}
:::

The filter matters in Power BI. If a reader selects another month, the narrative text does not change by itself. Microsoft's page, read in December 2026, says that the reader can press a refresh button for a new summary. Until then, the chart and the text can describe different months.

:::case
{"title":"The Friendly Monthly Summary","what":"An analyst added an AI summary to a monthly report. It said that repairs were faster than in the month before.","why":"Forty jobs were still open, so they had no repair time and were not counted. The average looked better than the work.","fix":"He added the number of open jobs beside the average, and one line about what is counted. Now he reads every summary next to the table."}
:::

:::tip
**Permission first.** A report can hold names, salaries or client costs. Do not copy it into a public AI tool, or any tool that your company has not approved. See [ten things never to paste](/insights-ai-never-paste).
:::

## What the Law Says: UK, EU, World

- **United Kingdom.** UK GDPR and the Data Protection Act 2018 apply when a report holds information about people, for example jobs for each technician. Accuracy is one of the principles. Important decisions about people that only a system makes have extra protections.
- **European Union.** The EU GDPR applies separately. Under the AI Act, tools that judge staff performance can be high-risk, and most of those duties start on 2 December 2027.
- **Rest of the world.** Rules differ by country.

More in [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world), which describes the position on 23 December 2026. This is general information, not legal advice.

:::checklist
{"title":"Try it now","items":[["search","Choose one sentence in a report and find its number"],["scale","Look for an average of percentages. How many jobs are behind it?"],["user-cog","Ask your administrator: is Copilot on, and do we still use Q&A?"]]}
:::

**Next in this series:** The UK Rules in Five Minutes

## Sources

- [Microsoft, Overview of Copilot for Power BI, read in December 2026](https://learn.microsoft.com/power-bi/create-reports/copilot-introduction)
- [Microsoft, Copilot in Power BI and Fabric, with the dates of the change, read in December 2026](https://learn.microsoft.com/fabric/iq/connectors/copilot-power-bi-fabric)
- [Microsoft, What's new in Power BI, November 2026 update](https://learn.microsoft.com/en-us/power-bi/fundamentals/whats-new)
- [Microsoft, Narrative visual with Copilot, read in December 2026](https://learn.microsoft.com/en-us/power-bi/create-reports/copilot-create-narrative)
- [Microsoft, Prepare your data for AI, read in December 2026](https://learn.microsoft.com/power-bi/create-reports/copilot-prepare-data-ai)
- [Microsoft, earlier Power BI updates, January 2026, end of Q&A](https://learn.microsoft.com/power-bi/fundamentals/desktop-latest-update-archive#january-2026-update)
- [Microsoft, Privacy and responsible use for Copilot in Power BI, read in December 2026](https://learn.microsoft.com/en-us/fabric/get-started/copilot-power-bi-privacy-security)
- [UK legislation, Data Protection Act 2018](https://www.legislation.gov.uk/ukpga/2018/12/contents)
- [EU AI Act, Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
