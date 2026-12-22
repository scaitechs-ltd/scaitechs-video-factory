# Legacy Modernisation: The Decisions That Matter Most: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; COBOL = "coh bol"; IT = "I T"; AWS = "A W S". Read at about 150 words a minute.

Spoken words: 1404. Estimated runtime at 150 wpm: 9:22 plus a 20 s end card.

## Part 1 (102 words, about 0.7 min)

### Hook

**NARRATION:** In December 2022, two UK regulators fined a bank forty-eight point six five million pounds for failures in operational resilience, after its move to a new IT platform in 2018.

That's from a Bank of England news release. Four years passed between the move and the fine. Some projects send their last bill very late.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get seven decisions to take before anybody chooses a technology, and one small sum that shows why the order of the work can matter more than its cost.

## Part 2 (153 words, about 1.0 min)

### Name the problem

**ADA:** Modernisation projects love to discuss languages, clouds and tools. Those choices matter less than people think.

What decides the result is usually a question that nobody asked in the first month. What problem are we solving, and what will we switch off?

That's decision one. Name the problem, in one sentence.

"The system is old" isn't a problem. Many old systems work very well. So do many old bridges.

A real problem has a cost or a risk that you can measure. "A price change takes nine weeks." "Each order is typed twice." "Two people can change this system, and one retires next year."

And look what happens with that last one. If the problem is two people with rare knowledge, a rewrite may not help at first. It needs those same two people, for years. Documentation and tests solve more of it, sooner.

One sentence, and the whole project may change direction.

## Part 3 (295 words, about 2.0 min)

### What you won't rebuild

**ADA:** Decision two. What will you not rebuild?

The most expensive sentence in this business is: "The new system must do everything the old one does."

It sounds safe. It means paying to rebuild screens that nobody opens, and rules that nobody needs.

So look at the evidence. Which programs ran, and which reports did somebody open, in the last thirteen months?

**CHALLENGER:** Why thirteen? A year has twelve.

**ADA:** Because some jobs run only at the year end. Look at a shorter period, and you can delete the one report the auditors wait for.

Then choose one word for each function. Stop, buy, move, rebuild or keep. And a business owner signs it, above all for "stop".

If one rule is the reason that customers stay, rebuild it with care. If it's only the way a 1998 printer worked, let it go.

### Choose a route

**ADA:** Decision three is the route. There are four, and each has a price.

Move the same program to new infrastructure. That's quick, but the old problems move with it.

Buy a product. Somebody else maintains it, but the business must change its habits.

Rewrite everything at once. You get a clean start, and no benefit until the end.

Or replace it in slices. A layer in front sends each request to the old part or the new part. Function by function, the new one grows and the old one ends.

That's called the strangler fig pattern, after a plant that grows around a tree. Microsoft and Amazon both describe it in their architecture guides. The price is that two systems must live together for a time.

No route is always best. Microsoft says itself when slices don't fit: when nobody can intercept the requests, or when the system is small and simple to replace whole.

## Part 4 (235 words, about 1.6 min)

### Six functions, two plans

**ADA:** Decision four is the order, and here's that sum. The example is invented.

An old system has six functions. Each costs ten thousand a month to run, and that money stops when the old function is switched off.

Plan A replaces everything in month twenty-four. One big day.

Plan B replaces one function every four months. It ends in month twenty-four too.

Same length. Same cost. By month twenty-four, plan A has saved nothing.

Now plan B. The first function goes off in month four, so it saves for twenty months. The next one saves for sixteen. Then twelve, eight, four, and the last one, zero.

Add them up. Sixty months, at ten thousand each. Six hundred thousand.

Nobody worked faster. They only switched things off earlier.

**CHALLENGER:** That looks too good. What's the catch?

**ADA:** There are two. The costs of the shared platform stay until the last function has gone, so write that limit under the sum.

And the saving is real only when something is switched off. If the old function keeps running "for safety", you pay for two systems, and plan B costs more than plan A.

A programme that stops at eighty per cent keeps both, and pays for both.

So which slice comes first? One that's useful, has few links to the rest, and wouldn't stop the business if it failed. Not the hardest. And not one that nobody will notice.

## Part 5 (251 words, about 1.7 min)

### One owner for the data

**ADA:** Decision five. Who owns each piece of data, while both systems run?

If a customer address can change in two places, it will soon have two values. And then two departments, each with a printout.

So write a simple table. For each kind of data, which system owns it today, and from which date the other one does.

Avoid changes in both directions for the same data. It looks flexible, and it creates conflicts that nobody can solve at three in the morning.

Between the two systems, put a translation layer. It keeps the codes and habits of the old system out of the new one. And plan its removal from the start, or it becomes your next legacy system.

### Prove it side by side

**ADA:** Decision six. How will you prove that the new one is right?

Documents say what a system should do. Only the system knows what it does.

So give both the same input, and compare the output, record by record. The old result stays the official one.

People then explain each difference. Sometimes it's one penny, because the old program cut off the third decimal and the new one rounds it. No document ever said so.

And sometimes the error is in the old system. Do you copy it, or correct it? If customers were charged with it for years, that's not a decision for a developer.

When the differences stay under the agreed limit, for the agreed time, the new system takes over. If nobody can explain them, don't go live.

## Part 6 (187 words, about 1.2 min)

### When to stop

**ADA:** The last decision is the one nobody wants to discuss. When do we stop?

The start is the best time to ask, because nobody has to defend anything yet.

Choose a few rules, with numbers. How many months without a new function going live? How far above the approved cost? How many key people have left without a replacement?

A rule that's met doesn't end the programme. It starts a meeting with the sponsor, in the same week. That's all. It simply makes silence impossible.

### The mistakes

**ADA:** Now the mistake that ties all of this together. Teams celebrate when the new system goes live.

It's a nice party. It's also early. The programme ends when the old system is off.

So put the switch-off in the plan and in the budget on the first day, with an owner. And decide early what happens to the history. Move it, or archive it.

The order of that work fits most systems. Freeze, prove, wait in the dark, and only then delete. Waiting in the dark means the old system is stopped but not deleted, so you hear who still needed it.

## Part 7 (181 words, about 1.2 min)

### Tomorrow morning

**ADA:** Tomorrow morning, take one old system, and one sheet of paper.

Write the problem in one sentence, with a number or a date in it. If you can't, that's your first finding.

Then ask for one list: the reports that somebody opened in the last thirteen months. It may be shorter than anybody expects.

And ask which old part could be switched off first, and when.

If you work in the public sector in the United Kingdom, the government publishes a framework to assess the risk of old systems. It was updated in August 2026, with a new definition of legacy IT. Others can use its questions as a checklist.

When the answers to all seven decisions fit on two pages, you're ready to talk about technology. Not before.

### Close

**ADA:** If you keep one thing, keep this. A new system is a cost. Switching off the old one is the benefit.

The article on the SCAITECHS website has the decision workbook, the stop rules and every source.

**NARRATION:** Thanks for watching. Put your own numbers in the sum before you choose a plan.
