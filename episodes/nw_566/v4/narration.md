# Why AI Gets Things Wrong, and How to Notice: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; GPT = "G P T"; BIRD reads as a word. Read at about 150 words a minute.

Spoken words: 1369. Estimated runtime at 150 wpm: 9:08 plus a 20 s end card.

## Part 1 (117 words, about 0.7 min)
### Hook

**NARRATION:** In one legal dispute, forty-five court cases were cited, and eighteen of them did not exist.

The High Court of England and Wales looked at it in a judgment of June 2025. The judges said that research done with AI needs a check against official sources.

**MEI:** I'm Mei, an AI-generated presenter.

An AI tool can be wrong, and still sound completely sure. After ten minutes, you'll know in plain words why that happens. You'll recognise four common mistakes in IT work. And for each one, you'll have a quick check that a beginner can do in a few minutes.

The court case and the studies are real. The two work orders that we'll meet later are invented.

## Part 2 (255 words, about 1.7 min)
### A very well-read guesser

**MEI:** Chat tools use a language model. That's a program that learned from a huge amount of text which words usually follow other words.

For grammar and common knowledge, that's excellent. For a rare fact, it's weak. Take one person's birthday. No pattern in the world can reveal it.

So there's a gap. And sometimes the model fills it with something false that sounds true. People call that a hallucination.

**CHALLENGER:** Why doesn't it just say, "I don't know"?

**MEI:** Good question. In September 2025, OpenAI published a research paper about exactly that. One reason, it says, is the way models are tested.

Many tests give a point for a right answer, and nothing for "I don't know". You remember this from school. An empty line gets nothing. A guess might get lucky. So the model learned to guess.

### Two models, one hard test

**MEI:** OpenAI also showed figures from its own test, with short factual questions.

The first model, o4-mini, almost never said "I don't know". Only in one per cent of cases. Its answers were wrong in seventy-five per cent.

The second model, GPT-5 thinking mini, said "I don't know" in fifty-two per cent of cases. It was wrong in twenty-six per cent.

And the right answers? Twenty-four per cent, and twenty-two. Almost equal. So in this test, all that guessing brought very little, except more wrong answers.

**CHALLENGER:** Wait. Three out of four answers are wrong?

**MEI:** Not in everyday use, no. This was a hard test, with two older models. It doesn't mean that seventy-five per cent of everyday answers are wrong.

## Part 3 (209 words, about 1.4 min)
### Mistake one: the perfect reference

**MEI:** Now the four mistakes. The first is the reference that doesn't exist. A book, a page or a link, and it looks perfect.

There's a study in Scientific Reports, from September 2023. It checked six hundred and thirty-six references, written by two ChatGPT models. With GPT-3.5, fifty-five per cent were invented. With GPT-4, it was eighteen per cent. Newer models may do better.

The warning sign is a perfect title without a link. The check is simple. Open it, and find the sentence. If you can't open it, you can't use it.

### Mistake two: yesterday's answer

**MEI:** The second mistake is old knowledge. A model learns until a certain day, the knowledge cut-off. After that day it knows nothing new, unless the tool can search the web or read your document.

Imagine a colleague who left on a long trip, and comes back without reading the news. Ask about the new version of a product, and you can get a confident description of the old one.

Some makers publish the date. Anthropic, for example, gives a cut-off date for each of its Claude models. It says that a model may not know later events.

The warning sign is an answer with no date and no version number. The check is the maker's current manual.

## Part 4 (239 words, about 1.6 min)
### Mistake three: the lovely total

**MEI:** The third mistake is the wrong sum. It surprises people. It's a computer, so surely it can count?

But a language model writes a number in the same way as a word. In research published in 2023, the standard GPT-4 of that time multiplied two three-digit numbers. It got only fifty-nine per cent of them right.

**CHALLENGER:** But today's tools have a calculator, don't they?

**MEI:** Some do. They use a calculator, or they run code in the background. But you often can't see if yours did.

So the warning sign is a total without steps. Repeat an important sum in a spreadsheet. It has no opinions, and it's very good at this.

### Mistake four: the query that runs

**MEI:** The fourth one is my favourite, because it's so quiet. SQL is a language for asking a database questions. A query can run perfectly, and still answer a different question.

There's a public test for this, called BIRD. AI systems get questions, and the test checks the SQL that they write. When we looked in December 2026, even the best system on the list was still below the figure for people, which is about ninety-three per cent. The list changes often, so check the current page.

And a 2025 study of one model looked at the wrong queries. There were six hundred and sixty-seven. In six hundred and fifty-eight of them, the error was in the meaning, not in the grammar.

So no error message helps you there.

## Part 5 (222 words, about 1.5 min)
### Two orders, three people, one pencil

**MEI:** Let's see it happen once, slowly, with our invented work orders. Get a pencil.

Order one hundred and one costs two hundred pounds. Order one hundred and two costs one hundred pounds.

Two people worked on the first order. One person worked on the second. So the labour table has three rows.

You ask the AI for the total cost of the orders that have labour. Both have labour. So the right answer is three hundred pounds.

The AI writes a neat query. It joins the orders to the labour, and adds up the costs. You run it. No error. And the screen says five hundred pounds.

Now draw the joined table. The join made one row for each person. Order one hundred and one, two hundred pounds. Order one hundred and one again, two hundred pounds. Then order one hundred and two, one hundred pounds.

There it is. The first order was counted twice.

**CHALLENGER:** And with my real data, who would ever see that?

**MEI:** Perhaps nobody, and that's why you test it small. Take a few invented rows, and work out the answer by hand first. Then count the rows before you add.

One detail is important. In your test, one order must have two people. If every order has only one, the total looks right, and the mistake stays hidden.

## Part 6 (228 words, about 1.5 min)
### What isn't a check

**MEI:** So for SQL, the warning sign is a total that surprises you. The check is a test with five rows.

Two things are not a check. The first is a confident tone. It says nothing about quality.

The second is the question "Are you sure?" It feels like a check. But the same tool gives the second answer. Use another source, or ask a colleague who knows the data.

**CHALLENGER:** If I check everything, I can do the work myself.

**MEI:** So don't check everything equally. Match the check to the damage.

A wrong idea for a meeting title costs nothing. A wrong query in a live system can cost a lot. So can a wrong number in a finance report. There, a person with knowledge checks, before anybody uses it.

### What the rules say

**MEI:** The UK's data protection regulator, the Information Commission, thinks in a similar way. How accurate a generative AI tool needs to be depends on its purpose. Facts that people rely on need more accuracy than ideas.

And the judgment from the beginning is from England and Wales. It's about lawyers, not about IT staff.

In the European Union, Article 4 of the AI Act was changed in July 2026. It requires organisations that provide or use AI systems to take measures that support the AI knowledge of their staff. In the rest of the world, rules differ by country.

## Part 7 (99 words, about 0.7 min)
### Tomorrow morning

**MEI:** Tomorrow morning, choose a subject that you know really well. Ask an AI tool for three sources on it. Then open each one, and look for the sentence.

Perhaps all three are perfect. Then you've lost a few minutes, and found some reading. Perhaps one of them doesn't exist. Then you've seen it yourself, on a day when it cost nothing.

**NARRATION:** Thanks for watching. The two work orders were invented. This is general information, not legal advice. Rules, products and test results change, so check the current official pages. The sources are with the article on the SCAITECHS website.
