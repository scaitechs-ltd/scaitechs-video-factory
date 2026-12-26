---
title: AI and Your Code: The Basics
lead: AI can write a small program in seconds. Checking it still takes a person. This article explains what a coding assistant does, shows a short piece of code that runs and is wrong, and gives you four checks before you use anything that an AI wrote.
theme: other
updated: 24 December 2026
photo: network
---
## Code Is a List of Instructions

**Code** is text that tells a computer what to do. A formula in a spreadsheet is a small cousin of it. A script that renames 200 files is code too, and so is a rule inside a maintenance system.

A **coding assistant** is an AI tool that helps you to write this text. Some work in a chat window. Others sit inside the program where developers write code, and suggest the next lines. Some can also change files and run commands by themselves: do not begin with those.

You do not need to be a developer to meet them. If you look after reports, scripts or settings, somebody may offer you one.

## Start With Reading, Not Writing

Many beginners ask for a finished program first. It is safer to begin with help to understand.

:::fig scale
{"title":"Four Jobs for a Coding Assistant","alt":"Four jobs, ordered by the help they give a beginner and the harm that a mistake can do. Explain code: high help, low harm. Write a test: high help, low harm. Write a small script: good help, medium harm. Change a live system: little help for a beginner, very high harm. The first job is highlighted as the best place to start.","heads":["Job","What you ask","Help for a beginner","Harm if wrong"],"rows":[["Explain","What does this code do?",4,1],["Test","Which cases can break it?",4,1],["Write","A small script, invented data",3,2],["Change","A live system",1,4]],"key":0,"note":"Our own judgement, to start a discussion."}
:::

Remember that code can belong to your employer or client. Ask before you paste it, even if the question is only "What does this do?"

## Code That Runs and Is Wrong

Here is an invented example in **Python**, a popular programming language. You ask for a function, a small reusable piece of code, that says if a job is late. An AI tool could write this:

```python
def is_late(due, today):
    return today > due
```

It is short and clean. If you give it real dates, it works. But your list comes from a spreadsheet, and the dates are **text**, written the British way: day, month, year. The computer then compares characters, one by one from the left, so it looks at the day before the month and the year.

We ran it for 23 December 2026:

| Due date | The code says | The truth |
|---|---|---|
| 22/12/2026 | Late | Late |
| 10/01/2027 | Late | Not late |
| 30/11/2026 | Not late | Late |

The first line is right by luck. If you test only that one, you trust the code. The corrected version turns the text into real dates first:

```python
from datetime import datetime

def is_late(due, today):
    day_first = "%d/%m/%Y"
    return (datetime.strptime(today, day_first)
            > datetime.strptime(due, day_first))
```

With this version, all three answers were right. An empty date stops it with an error, so that case needs a decision too. A job that is due today counts as "not late". Is that what your team wants? No AI tool can know. That is a decision for people.

:::fig change
{"title":"From a Blind Request to a Clear One","alt":"A comparison of two requests for the same function. The blind request says: write a function for late jobs. It does not name the date format, does not say what happens on the due day, and gives no examples. The clear request says that dates are text with the day first, that a job due today is not late, and gives three examples with the expected answers.","left":"Blind request","right":"Clear request","rows":[["circle-x","Check if a job is late","calendar","Dates are text, day first"],["circle-x","Due today: not mentioned","list-checks","Due today is not late"],["circle-x","No examples","clipboard-check","Three dates with the right answer"]],"note":"Invented example.","bg":"blue"}
:::

## A Package That Does Not Exist

Developers rarely write everything. They add **packages**, which are ready-made pieces of code from the internet. An AI tool sometimes recommends a package that nobody ever made.

Researchers presented a large study of this problem at the USENIX Security conference in 2025. They call it **package hallucination**. How often it happens depends on the AI model, and newer models may do better or worse. We give no percentage here, because we could not check the figures again for this article. The study is in the sources.

:::warn
**This is a security risk, not only a nuisance.** A criminal can publish a harmful package under the invented name and wait. Never install a package only because an AI named it. Find its official page, and ask your security or development team.
:::

## Does It Save Time? The Evidence Is Mixed

**A positive result.** The UK government tested coding assistants in the public sector and published the results in September 2025. The reported saving was 56 minutes a day on average. Before you repeat such a number, look in the report for how it was found. An estimate by the users is not the same as a measurement.

**A different result.** The research group METR ran a trial with experienced developers in early 2025. They were 19% slower with AI. In February 2026, METR announced that it was changing the design of its experiment. So the old result may not describe today's tools. We could not confirm the number of participants for this article. Check it in the study before you quote the result.

So be careful with any single number. Measure with your own small tasks, and count the time for checking too.

## Four Checks Before You Use It

:::fig steps
{"title":"From AI Draft to Code You Can Use","alt":"Four steps. Read: explain each line in your own words. Test: use normal, empty and strange cases with invented data. Review: a second person looks at it. Release: put it in a test system first, and keep the old version. The first step is highlighted, because code that nobody understands should stop there.","items":[["eye","Read: can you explain each line?"],["bug","Test: normal, empty and strange cases"],["users","Review: a second person looks"],["rocket","Release: test system first"]],"hot":0,"hotlabel":"If not, stop here","cols":4}
:::

This order is our own suggestion. Two simple rules stand behind it: use only code that you understand, and remember that a person stays responsible for it, with or without AI. The UK government also publishes advice on coding assistants for its own developers. You find it in the sources.

**Secrets** are passwords and access keys. Some assistants read the files around the one that you are editing. A password in a forgotten file can travel with them. If you think that this happened, tell your security team at once, so that they can change it.

:::case
{"title":"The Script That Worked on Monday","what":"A support analyst used an AI script to close old test tickets. It worked with ten tickets, so she planned to run it on all of them.","why":"The script treated an empty date as \"very old\". New tickets without a date would have been closed too.","fix":"A colleague asked, \"What happens when the date is empty?\" They added that case, tested it on a copy, and kept a list of every change."}
:::

## What the Law Says: UK, EU, World

- **United Kingdom.** The Copyright, Designs and Patents Act 1988 covers who owns code. In March 2026 the government proposed to remove its special rule for works made by a computer alone. When our guide was checked on 23 December 2026, the Act had not changed. Your contract may also say who owns your code.
- **European Union.** Copyright rules are separate, and national laws matter too. An ordinary coding assistant is normally not a high-risk system under the AI Act, but the use decides.
- **Rest of the world.** Rules on ownership of AI-made work differ.

More in [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

:::checklist
{"title":"Try it now","items":[["message-circle","Ask an approved AI tool to explain the first function in this article"],["message-circle-question-mark","Ask: which dates would give a wrong answer?"],["calendar","Test one date yourself, with pencil and paper"]]}
:::

**Next in this series:** AI in Maximo and CAFM: The Basics

## Sources

- [GOV.UK, AI Insights: AI coding assistants for developers in government](https://www.gov.uk/government/publications/ai-insights/ai-insights-ai-coding-assistants-for-developers-in-hmg-html)
- [GOV.UK, AI coding assistant trial, findings report, September 2025](https://www.gov.uk/government/publications/ai-coding-assistant-trial/ai-coding-assistant-trial-uk-public-sector-findings-report)
- [USENIX Security 2025, Spracklen and others, package hallucinations](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen)
- [METR, study of experienced developers in early 2025, July 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
- [METR, change of its experiment design, 24 February 2026](https://metr.org/blog/2026-02-24-uplift-update/)
- [UK legislation, Copyright, Designs and Patents Act 1988](https://www.legislation.gov.uk/ukpga/1988/48/contents)
- [EU AI Act, Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
