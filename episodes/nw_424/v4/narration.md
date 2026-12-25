# From Free Text to Real Fields: Find Make, Model and Serial Number in Old Descriptions: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; AI = "A I"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1487. Estimated runtime at 150 wpm: 9:55 plus a 20 s end card.

## Part 1 (112 words, about 0.7 min)

### Hook

**NARRATION:** Ninety pumps, and all of them have the same serial number. It looks a lot like a phone number.

It was a phone number.

**ADA:** I'm Ada, an AI-generated presenter.

Those pumps are invented, like every record in this film. But the mistake is easy to make. Somebody wrote a rule to find serial numbers in old descriptions, and nobody checked what the rule had found.

The idea itself is good. The maker and the serial number of your assets may already be in your system, hidden inside long text. You'll learn how to get them out, how to measure the errors, and how to load the result without damaging what people wrote.

## Part 2 (227 words, about 1.5 min)

### A person can read it, the system can't

**ADA:** Imagine one line of text. Supply fan motor, make Brightwell, then a model, then the letters S and N, and a number.

You read it, and you know three things. The system knows none of them, because they sit in one text field. It can't list all motors from that maker. It can't find one unit in a recall.

The usual answer is a site survey, and that's still the best way to be sure. But thousands of visits cost money. So first take what the old text already gives you. Then send people only where it gives nothing.

### Read two hundred lines

**ADA:** Before you write any rule, take two hundred descriptions at random, and read them. It takes about an hour, and it shows you more than any tool.

You'll see that people have many ways to say the same thing. The serial number has several labels. One maker has three spellings, and one of them is simply wrong.

You'll see a label with nothing useful after it, such as "not available". You'll see a fire door, with nothing to find at all.

And you'll see a line like this: "See Alder manual for Brightwell controls." Two makers, and only one is the answer.

Write these patterns down first. The list of maker spellings is worth the most, because you can use it again for suppliers and for spare parts.

## Part 3 (324 words, about 2.2 min)

### Two small rules

**ADA:** Two small rules do most of the work.

The first looks for known makers. It counts how many different makers appear. If there's one, that's a proposal. If there are two or more, that's a question for a person.

The second looks for a serial number, but only directly after a complete label. And it wants at least one digit. So a label followed by "not available" gives nothing, and that's correct.

The article has both rules in one query. It was tested on six invented descriptions, in a database called DuckDB. Other databases need changes, so test the patterns first. In Oracle, these patterns find nothing, and give no error. And SQL Server only runs such patterns from version 2025.

Here's what happened. Four lines gave a proposal. The fire door gave nothing. And the line with two makers went to a person for review.

One maker's name was spelled wrongly, and the rule still found it. Not because the formula was clever, but because that spelling was on the list.

A small technical point. If a maker's name contains a sign, such as a dot or a plus, that sign has a special meaning in a pattern. Escape it first, or the rule finds the wrong text. And if the name ends with such a sign, test it on its own, because the rule can still miss it.

And one serial number starts with two zeros. Keep them. A serial number is text, even when it looks like a number.

### Back to the pumps

**ADA:** So what went wrong with our ninety pumps? Each description ended with the word "service", and a phone number.

The first version of the rule looked for the letters S, E, R anywhere. It found them at the beginning of "service", and took the next group of digits.

Now the rule needs a complete label. And a second check lists every serial number that appears more than once for the same maker.

## Part 4 (224 words, about 1.5 min)

### Where to stop

**CHALLENGER:** If the rules work so well, why not pull out the model number too?

**ADA:** You can, but it's harder. Model numbers have no common form. A rule that takes the next word after the maker will find a real model on one line. On the next line, it'll find the word "boiler".

So go maker by maker. Start with the makers that have the most assets, look at how each one writes its models, and make one pattern for each. Stop when a new pattern finds fewer assets than it's worth. The rest goes to the survey.

### The year is a trap

**ADA:** The installation year is the worst of all. "Replaced 2019." What was replaced? The asset, its motor, or a small gasket?

Propose a year only when the words are clear, and let a person confirm it.

### What about AI?

**ADA:** A language model can read text that no pattern can. It can also return a serial number that isn't in the text, and look just as sure.

If you use one, keep the same frame. Proposals go into new columns, and each field gets its own sample. Then add one test that's easy to automate. Every value it returns must appear, letter by letter, in the original description.

And be careful before any text leaves your systems. Descriptions can hold names, phone numbers and door codes. Check what your organisation allows.

## Part 5 (233 words, about 1.6 min)

### How many are wrong?

**ADA:** Suppose your rule fills six thousand serial numbers. It looks like a success. How many of them are wrong?

Take a random sample. Compare it with the text and, where you can, with the plate on the machine.

**CHALLENGER:** Fifty checks, and forty-seven are right. That's ninety-four per cent, so are we done?

**ADA:** Not yet, because a small sample has a wide margin. With fifty checks, the true figure probably lies between eighty-four and ninety-eight per cent. You don't know much.

Check two hundred, with the same ninety-four per cent, and the range is ninety to ninety-seven. Now you can make a decision. Going on to four hundred adds less.

Take one sample for each rule, not one for everything. A good maker rule can hide a bad serial rule in the average.

And agree the limit with the owner before you look at the result. A wrong maker in a report is a small problem. A wrong serial number in a safety recall is a serious one.

### Half of the truth

**ADA:** Now an important limit. When you compare the value with the text, you learn that the rule read the text correctly. You don't learn that the text was right.

Maybe somebody typed it wrongly years ago. Maybe the motor was changed, and the description wasn't. The rule can't know that. It only reads.

So for safety-critical assets, a competent person checks the plate on the machine.

## Part 6 (193 words, about 1.3 min)

### Proposals, not facts

**ADA:** Now you can load the result. But load it as a proposal, not as a fact.

Keep the original text. Write the proposals into new columns. Test your sample. Then fill only the fields that are empty.

Never overwrite a value that a person entered. If the text and the field disagree, put the asset on the review list. That disagreement is useful news, because it shows you where to look closer.

Then mark where each value came from. "From text, rule version three" tells the next reader one thing. "Seen on site" tells them something else. Without that mark, both look equally true.

And never delete the text. It may hold a warning, a key code, or a location that no rule was looking for.

### Let the next visit finish the job

**ADA:** That mark also gives you a cheap way to finish. An engineer will visit the asset anyway, at the next planned maintenance. Show them the proposed serial number. They look at the plate, and they confirm it or correct it.

So every planned visit makes the register a little better, without a special project. The survey team can go to the assets where the rules found nothing.

## Part 7 (174 words, about 1.2 min)

### Your first hour

**ADA:** Tomorrow, give this one hour. Take two hundred random descriptions, and read them with a pencil in your hand.

Write down every spelling of every maker. Write down every label that people used for a serial number. Don't write a rule yet.

At the end of the hour, you'll have the most valuable part of the whole job. If a line has two makers, mark it. If a line has nothing, mark that too, because those assets go to the survey. And you'll know whether your text is worth more work, or whether the survey is the better way.

### Close

**ADA:** Old descriptions were written by people who wanted to help the next person. With two small rules and an honest sample, they still can.

The query, the table of sample sizes and a plan for the first week are in the article on the SCAITECHS website.

**NARRATION:** Thank you for watching. All names, assets and records were invented. Run the rules on a copy first, and test them on your own release and your own data.
