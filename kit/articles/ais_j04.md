---
title: Why AI Gets Things Wrong, and How to Notice
lead: An AI tool can be wrong and still sound completely sure. This article explains in plain words why that happens, shows four common mistakes in IT work, and gives you simple checks that a beginner can do in a few minutes.
theme: other
updated: 24 December 2026
photo: fiber
---
## It Predicts Words, and It Learned to Guess

Chat tools use a **language model**: a program that learned from a huge amount of text which words usually follow other words. That is excellent for grammar and common knowledge. It is weak for a rare fact, such as one person's birthday, because no pattern can reveal it.

When the model fills such a gap with something false that sounds true, people call it a **hallucination**.

In September 2025, OpenAI published a research paper about this. One reason, it says, is the way models are tested. Many tests give a point for a right answer and nothing for "I don't know". So a guess pays, as in a school exam.

:::fig bars
{"title":"Guessing Brings More Wrong Answers","alt":"Two bars from one test of short factual questions, published by OpenAI in September 2025. The model o4-mini, which said I do not know in only 1 per cent of cases, gave a wrong answer in 75 per cent. The model gpt-5-thinking-mini, which said I do not know in 52 per cent of cases, gave a wrong answer in 26 per cent.","items":[["Usually guesses",75,"75%",true],["Often says: I don't know",26,"26%"]],"why":"Share of wrong answers. Right answers were almost equal: 24% and 22%","note":"OpenAI's own figures, SimpleQA test, 5 September 2025. Models: o4-mini and gpt-5-thinking-mini."}
:::

This was a hard test with two older models. It does not mean that 75% of everyday answers are wrong.

## Four Mistakes You Will Meet in IT

:::fig quad
{"title":"Four Common Mistakes","alt":"Four mistakes. False references: a book, page or link that does not exist. Old knowledge: the answer describes an earlier version. Wrong sums: a number that looks right but is not. SQL that runs but is wrong: there is no error message, and the total is false.","items":[["book-open","False references","The page or link does not exist","purple"],["hourglass","Old knowledge","The answer fits an earlier version","blue"],["gauge","Wrong sums","The number only looks right","yellow"],["database","SQL that runs but is wrong","No error message, false total","coral"]]}
:::

### False References

A study in Scientific Reports (September 2023) checked 636 references written by two ChatGPT models. With GPT-3.5, 55% were invented. With GPT-4 it was 18%. Newer models may do better.

It reaches real work. In a judgment of 6 June 2025, the High Court of England and Wales looked at a case where 18 of 45 cited cases did not exist. The judges said that AI research needs a check against official sources.

### Old Knowledge

A model learns until a certain day, the **knowledge cut-off**. After that day it knows nothing new, unless the tool can search the web or read your document. Anthropic, for example, publishes [a cut-off date for each of its Claude models](https://support.claude.com/en/articles/8114494-how-up-to-date-is-claude-s-training-data), and says that a model may not know later events.

So a question about a new version can bring an old answer, without a warning.

### Wrong Sums

A language model writes a number in the same way as a word. In research published in 2023, the standard GPT-4 of that time got only 59% of multiplications with two three-digit numbers right. Some tools now use a calculator or run code in the background. You often cannot see if yours did, so repeat an important sum in a spreadsheet.

### SQL That Runs but Is Wrong

**SQL** is a language for asking a database questions. A query can run perfectly and still answer a different question.

The public BIRD test gives AI systems questions and checks the SQL that they write. On 22 December 2026, the best system on its list had 83.62%, and that list changes often. The figure for people is 92.96%. In a 2025 study of one model, almost all the wrong queries (658 of 667) were errors of meaning, not of grammar. No error message helps you there.

## See It Once With Two Work Orders

This example is invented. A small table has two work orders: number 101 costs £200 and number 102 costs £100. Two people worked on 101, and one person on 102. You ask for the total cost of the orders that have labour. The AI writes:

```sql
SELECT SUM(w.est_cost) AS total_cost
FROM work_orders w
JOIN labour l ON l.wo_id = w.wo_id;
```

The answer is £500. The right answer is £300. `JOIN` connects two tables. Here it made one row for each person, so order 101 was counted twice.

:::fig chain
{"title":"How a Query That Runs Gives a Wrong Total","alt":"A flow of three boxes with invented data. Two work orders cost 200 and 100 pounds, together 300. The join with three labour rows repeats order 101. The sum then shows 500 pounds. The middle box is highlighted as the place where the mistake starts. Good way: count the rows before you add. Bad way: trust the query because there is no error.","items":[["clipboard-list","Two orders","£200 and £100, so £300"],["git-merge","Joined to labour","Order 101 appears twice"],["triangle-alert","Total shown","£500, with no error"]],"key":1,"good":"Count the rows before you add","bad":"Trust it because it runs"}
:::

You can find this with two orders, three labour rows and a pencil. One order must have two people, or the total looks right.

## How a Beginner Can Notice

:::fig matrix
{"title":"The Warning Sign and the Quick Check","alt":"A table with four rows. Reference: the sign is a perfect title without a link; the check is to open it and find the sentence. Version: the sign is no date or version number; the check is the maker's current manual. Sum: the sign is a total without steps; the check is a spreadsheet. SQL: the sign is a total that surprises you; the check is a test with five rows.","heads":["Warning sign","Quick check"],"rows":[{"icon":"book-open","label":"Reference","color":"purple","cells":["Perfect title, no link","Open it and find the sentence"]},{"icon":"hourglass","label":"Version","color":"blue","cells":["No date or version number","Read the maker's current manual"]},{"icon":"gauge","label":"Sum","color":"yellow","cells":["A total without steps","Repeat it in a spreadsheet"]},{"icon":"database","label":"SQL","color":"coral","cells":["The total surprises you","Test it with five rows"]}]}
:::

A confident tone is not a sign of quality. Asking "Are you sure?" is not a check either, because the same tool gives the second answer. Use another source, or a colleague who knows the data.

:::warn
**Match the check to the damage.** A wrong idea for a meeting title costs nothing. A wrong query in a live system, the one that people work with, or a wrong number in a finance report, can cost a lot. There, a person with knowledge checks before anybody uses it.
:::

## What the Law Says: UK, EU, World

- **United Kingdom.** The data protection regulator, the Information Commission (until 30 September 2026 the Information Commissioner's Office, ICO), says that how accurate a generative AI tool needs to be depends on its purpose. Facts that people rely on need more accuracy than ideas. The judgment above is from England and Wales and is about lawyers, not IT staff.
- **European Union.** Article 4 of the AI Act, changed in July 2026, requires organisations that provide or use AI systems to take measures that support the AI knowledge of their staff.
- **Rest of the world.** Rules differ by country.

Dates and official texts are in our guide of 23 December 2026, [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

:::checklist
{"title":"Try it now","items":[["book-open","Ask for three sources on a subject you know, and open each one"],["calendar","Ask the tool for its knowledge cut-off, then compare with the maker's page"],["database","Test one AI query on five invented rows"]]}
:::

Next in this series: Where Does My Data Go?

## Sources

- [Kalai, Nachum, Vempala and Zhang, Why Language Models Hallucinate, 4 September 2025](https://arxiv.org/abs/2509.04664)
- [OpenAI, Why language models hallucinate, 5 September 2025](https://openai.com/blog/why-language-models-hallucinate/)
- [Scientific Reports, fabricated references by ChatGPT, 7 September 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10484980)
- [High Court, Ayinde and Al-Haroun, 2025 EWHC 1383 (Admin), 6 June 2025](https://www.judiciary.uk/wp-content/uploads/2025/06/Ayinde-v-London-Borough-of-Haringey-and-Al-Haroun-v-Qatar-National-Bank.pdf)
- [Allen Institute for AI, Faith and Fate, 17 November 2023](https://allenai.org/blog/faith-and-fate-limits-of-transformers-on-compositionality-d90726d635ef)
- [BIRD, text-to-SQL test and results, read in December 2026](https://bird-bench.github.io)
- [Liu and others, NL2SQL-BUGs, KDD 2025, version of 15 June 2025](https://arxiv.org/pdf/2503.11984)
- [ICO, accuracy of training data and model outputs, no date shown](https://ico.org.uk/about-the-ico/what-we-do/our-work-on-artificial-intelligence/response-to-the-consultation-series-on-generative-ai/accuracy-of-training-data-and-model-outputs/)
