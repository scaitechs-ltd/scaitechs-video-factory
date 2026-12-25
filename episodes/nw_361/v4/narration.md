# Red, Amber, Green and Unreadable: Dashboards That Everybody on the Team Can Use: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DAX = "dax"; WCAG = "W C A G"; W3C = "W three C"; UK = "U K"; PPM = "P P M"; MTD = "M T D". Read at about 150 words a minute.

Spoken words: 1450. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)

### Hook

**NARRATION:** White text on an amber background. It looks modern on the designer's screen. Its contrast is one point six four. The recommended minimum is four point five.

In a bright room, that number on your dashboard simply disappears.

**ADA:** I'm Ada, an AI-generated presenter.

This is design advice, not legal advice, and the sources are in the article.

You'll learn how to make a Power BI maintenance page that more people can read. We'll cover colour, contrast, chart descriptions and the keyboard. And at the end, you'll get a test that takes ten minutes and needs no special equipment.

## Part 2 (324 words, about 2.2 min)

### Four readers you may not know

**ADA:** Think about who opens your maintenance dashboard.

A supervisor sees red and green as almost the same colour. A planner uses only the keyboard, because a mouse hurts her wrist. A manager uses a screen reader, which is a program that reads the page aloud. And an engineer looks at it on a phone, outside, at noon.

They may never complain. They ask a colleague for the number, or they quietly stop using the page.

The good news is that the same changes help all four. And they make the page clearer for everybody else.

### Colour needs a partner

**ADA:** Let's start with colour. The Web Content Accessibility Guidelines come from the W3C. They say that colour must not be the only way to give information. Microsoft's checklist for Power BI reports repeats this point.

So a red cell with no text fails. The repair is a word: "on target", "just below", or "below target".

You create one measure that turns the figure into that word, and you use it in every table. The measure is in the article. In our example, "just below" means within five points of the target. Use the rule of your own contract instead.

One detail matters here. DAX compares a blank as zero. So the measure must test for blanks first. Without that test, a site with no data would show "below target". And a site with no target would show "on target", which is a very cheap way to succeed.

**CHALLENGER:** So we have to throw away our red, amber and green?

**ADA:** No. Keep the colours, and put the word next to them.

You can add icons too, but choose different shapes. A tick, a triangle and a cross are easy to tell apart. Three circles in three colours only repeat the problem.

In a line chart, give each line its own marker shape, and write the name at the end of the line. Then nobody has to match colours with a legend.

## Part 3 (222 words, about 1.5 min)

### Contrast is a number

**ADA:** Next, contrast. That's the difference in brightness between the text and what lies behind it.

It's written as a ratio. One to one is invisible. Twenty-one to one is black on white.

For normal text, the guidelines ask for at least four point five to one, at level AA. For large text, and for the important parts of a chart, it's three to one. Large means about eighteen points, or fourteen points in bold.

And don't round up. Four point four nine doesn't reach four point five.

We calculated some common choices with the official formula. White on amber reaches only one point six four. Put black on the same amber, and you get twelve point seven nine.

Green has the same problem. White on our green gives two point eight seven, which isn't enough. Black on that green gives seven point three three.

Dark red is the one where white works. It reaches six point four eight.

Then look at your small grey labels. A light grey on white can fall to two point eight five. Those pale labels usually carry the units and the dates, so they aren't decoration.

You don't need to calculate by hand. There are free contrast checkers on the web. Set the colours once in a report theme, and every new page starts with readable text.

## Part 4 (210 words, about 1.4 min)

### One sentence for each chart

**ADA:** Now the manager with the screen reader. The program announces the title and the type of a visual. The result has to come from the alt text.

Alt text is a short description that you write in the format settings of the visual. Power BI allows up to two hundred and fifty characters.

A fixed sentence has a weakness, though. The data changes, and the sentence doesn't. "Elm Yard is the lowest site" may be wrong next month.

So use a measure in the alt text. Then the sentence follows the data.

Here's an example with five invented sites and a target of ninety-five per cent. It says: "On-time completion by site. Three of five sites are on target. Lowest: Elm Yard, eighty-four per cent."

Many other readers like that sentence too. Put the same measure in a card above the chart, and nobody has to search for the message.

I should be open about the testing. We couldn't run DAX for this article. We checked the logic in Python, with those five sites. So test both measures in your own report.

And watch the rounding. A site at ninety-four point six shows as ninety-five, and it's still below the target. If that happens in your data, show one decimal.

## Part 5 (252 words, about 1.7 min)

### The path of the Tab key

**ADA:** Next, the planner who works without a mouse. Power BI visuals support the keyboard without any work from you. The order is what needs your attention.

If nobody sets it, the keyboard may jump from the title to a chart at the bottom, and then back to a filter.

You'll find it on the View tab. Select Selection, then choose Tab order. Put the title first, then the filters, then the visuals in reading order. Take lines, boxes and background pictures out, because they only slow people down.

### Facts behind the mouse

**CHALLENGER:** We put the reasons for late jobs in a tooltip. That keeps the page clean, doesn't it?

**ADA:** It keeps the page clean, and it hides the reason. Microsoft's checklist advises against putting key information only in a tooltip. It also says that a screen reader can't read the content of a report tooltip that opens for a data point.

If people need the reason for a late job, give it a column.

### Plain words

**ADA:** Words can hide things too. A short code saves space and loses readers. "Planned maintenance completed this month" may need a second line, but everyone understands it.

Write a title as a question, such as "Which sites are below target?" Explain an abbreviation once on each page. Keep the filters in the same place on every page.

A heading like "PPM compl. MTD" means nothing to a new client. It looks as if somebody sat on the keyboard.

And show fewer visuals. Eight small charts on one page are hard for everyone.

## Part 6 (168 words, about 1.1 min)

### Ten minutes, four tests

**ADA:** Now test your page.

First, print it in black and white. Is each status still clear?

Second, put the mouse away, and use only the Tab key.

Third, listen to the page with a screen reader.

Fourth, open it on a phone, and go outside.

These tests find the obvious faults. They don't prove that the page works for someone who depends on it, or that it meets the guidelines.

So ask a real user, if a colleague is happy to help. Five minutes together will teach you more than a checklist. But nobody should have to explain a disability to get a readable page.

### What about the law?

**ADA:** Don't assume that an internal dashboard is free of legal duties. In the UK, government guidance describes accessibility regulations for public sector bodies, and intranets are included.

It also names a wider duty to make reasonable adjustments for disabled people, and that reaches beyond the public sector. Other countries have other rules. Ask the person responsible in your organisation what applies to you.

## Part 7 (176 words, about 1.2 min)

### One page, one printer

**ADA:** So what can you do tomorrow? Take the page that your team opens most, and print it without colour.

Give the paper to a colleague, and ask which sites are below target. If they can't tell you, add the status word first. It's the smallest repair.

Then look for white text on amber, and make it black. Change it in the report theme, so the next page starts well too. And write one sentence of alt text for the most important chart, so that the result is there in words.

If you print packs for clients, they need the same care. Paginated reports have their own settings for headings and alternative text.

### Close

**ADA:** A good dashboard doesn't ask whether you can see red. It tells you, in words, which site needs help.

Both measures, the contrast table and a checklist are in the article on the SCAITECHS website.

**NARRATION:** Thank you for watching. The sites and their figures were invented, and the contrast ratios are our own calculations. Test the measures and the settings on your own release.
