# AI and Your Code: The Basics: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks". Read at about 150 words a minute.

Spoken words: 1455. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (105 words, about 0.7 min)
### Hook

**NARRATION:** A job is due in January. It's still December, and the new list already calls it late.

So somebody phones the technician, and asks why he's behind. He isn't. The list is wrong, and an AI tool wrote the code behind it in seconds.

**MEI:** I'm Mei, an AI-generated presenter.

After ten minutes, you'll know why that list is wrong, even if you've never written code. You'll know what to ask an AI first, and four checks before you use anything that it wrote.

The late list is invented, and so is the phone call. But we ran the code, and the mistake is quite real.

## Part 2 (266 words, about 1.8 min)
### You may have code already

**MEI:** Code is text that tells a computer what to do. A formula in a spreadsheet is a small cousin of it. A script that renames two hundred files is code. So is a rule inside a maintenance system.

So you don't need to be a developer to meet it. If you look after reports, scripts or settings, somebody may offer you a coding assistant. That's an AI tool that helps you to write this text.

Some work in a chat window. Others sit inside the developer's program, and suggest the next lines. And some can change files and run commands by themselves. Don't begin with those.

### Begin by reading

**MEI:** Many beginners ask for a finished program first. I understand that. It's a bit like starting a cookery course with a wedding cake.

Here's our own ladder, to start a discussion.

On the lowest step, the AI explains. "What does this code do?" That helps a beginner a lot, and a mistake does little harm.

On the next step, it helps you to test. "Which cases can break this?" Again, a lot of help and little harm.

Then it writes a small script, with invented data. That's good help, and medium harm if it's wrong.

And at the top, it changes a live system. For a beginner, that's little help and very high harm. So stay off that step.

**CHALLENGER:** If I only ask what it does, I can paste any code, right?

**MEI:** Ask first, even for that. Code can belong to your employer, or to your client. A small question can still carry somebody else's property out of the building.

## Part 3 (336 words, about 2.2 min)
### Three dates

**MEI:** Now to our list. You ask an AI for a function, a small reusable piece of code. It should say whether a job is late.

The answer has two lines. Is today greater than the due date? Then it's late. It's short, it's clean, and with real dates it works.

But your list comes from a spreadsheet. There, the dates are text, in the British order: day, month, year. And with text, the computer compares characters from the left, one by one. So it looks at the day first.

We ran it for the twenty-third of December 2026, with three jobs.

The first was due on the twenty-second of December. The code says late. Correct.

The second is due on the tenth of January 2027. The code says late. Twenty-three is more than ten, and it never got as far as the year. That's our poor technician.

The third was due on the thirtieth of November. The code says not late. Thirty is more than twenty-three, so that job can sleep on in peace.

One right out of three. And the right one was luck.

**CHALLENGER:** But I would have tested it. With yesterday's date, probably.

**MEI:** Exactly. And yesterday's date is the one that works. You'd have trusted the code by lunchtime.

### Ask like a colleague

**MEI:** The better version turns the text into real dates first, and then compares. With that, all three answers were right.

But it leaves two questions for you. An empty date stops it with an error. What should happen there? And a job that's due today counts as not late. Is that what your team wants?

No AI tool can know that. People have to decide it.

So put it into the request. The blind request says, "Check if a job is late." The clear one says three more things. The dates are text, with the day first. A job due today isn't late. And here are three dates, with the right answers.

That's how you'd explain it to a new colleague on the first day.

## Part 4 (140 words, about 0.9 min)
### The package nobody made

**MEI:** Here's a trap that sounds like a joke, but isn't one.

Developers rarely write everything. They add packages, which are ready-made pieces of code from the internet. And sometimes, an AI tool recommends a package that nobody ever made.

Researchers presented a large study of this at a security conference in 2025, USENIX Security. They call it package hallucination. How often it happens depends on the AI model, and newer models may do better or worse. I won't give you a percentage, because we couldn't check the figures again.

**CHALLENGER:** If it doesn't exist, the installation just fails. Where's the danger?

**MEI:** Somebody can fill the gap. A criminal can publish a harmful package under that invented name, and wait.

So never install a package only because an AI named it. Find its official page. And ask your security or development team.

## Part 5 (181 words, about 1.2 min)
### Does it save time?

**CHALLENGER:** All this checking. Does it save any time at all?

**MEI:** The honest answer is that the evidence is mixed. Let me give you two results.

The UK government tested coding assistants in the public sector, and published the results in September 2025. The reported saving was fifty-six minutes a day, on average. That's a lovely number for a slide. But before you repeat it, look in the report for how it was found. An estimate by the users isn't the same as a measurement.

A research group ran a trial with experienced developers in early 2025. They were nineteen per cent slower with AI. Slower.

And that number needs care too. In February 2026, the group announced that it was changing the design of its experiment. So the old result may not describe today's tools. We couldn't confirm the number of participants either. Check it in the study, which is linked in the article, before you quote the result.

Trust no single number. Measure your own small tasks. And when you stop the clock, make sure that the checking is included.

## Part 6 (321 words, about 2.1 min)
### Four checks

**MEI:** Here are the four checks, in the order that we suggest.

Read. Can you explain each line in your own words? If not, stop here. The other three checks can't save code that nobody understands.

Test. Use normal, empty and strange cases, with invented data.

Review. A second person looks at it.

Release. Put it in a test system first, and keep the old version.

Here's an invented case that shows why. An analyst had an AI script to close old test tickets. She tried it with ten tickets, and it worked. So she planned to run it on all of them.

Then a colleague asked what happens when the date is empty. The script treated an empty date as "very old". So it would have closed new tickets too, just because they had no date yet.

They added that case, and tested it on a copy. And they kept a list of every change.

### Secrets and ownership

**MEI:** Two more things before you start.

Secrets are passwords and access keys. Some assistants read the files around the one that you're editing. So a password in a forgotten file can travel with them. If you think that this happened, tell your security team at once, so that they can change it.

And who owns the code? In the United Kingdom, the Copyright, Designs and Patents Act 1988 covers that. In March 2026, the government proposed to remove its special rule for works made by a computer alone. When our guide was checked on the twenty-third of December 2026, the Act hadn't changed. Your contract may also say who owns your code.

In the European Union, copyright rules are separate, and national laws matter too. An ordinary coding assistant is normally not a high-risk system under the EU's AI Act, but the use decides. Elsewhere, the rules on ownership of AI-made work differ.

Whoever owns it, a person stays responsible for it. With or without AI.

## Part 7 (106 words, about 0.7 min)
### Tomorrow morning

**MEI:** Tomorrow morning, don't ask an AI to write anything.

Open the article, and copy its first function, the two-line one. Ask an approved AI tool to explain it. Then ask, "Which dates would give a wrong answer?"

And test one date yourself, with pencil and paper. The pencil needs no update and no licence.

### Close

**MEI:** Code that runs has passed the easiest test. The next one is yours.

**NARRATION:** Thanks for watching. The late list and the ticket story were invented. This is general information, not legal advice. Tools and rules change, so check the current official pages. The sources are with the article on the SCAITECHS website.
