# Score Every Interface: Effort Estimation for the Move to Maximo Application Suite 9.2: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1547. Estimated runtime at 150 wpm: 10:19 plus a 20 s end card.

## Part 1 (102 words, about 0.7 min)

### Hook

**NARRATION:** Twelve interfaces, ten days each. A hundred and twenty days. It's the tidiest line in the whole project plan.

Now take twelve invented interfaces and score them one by one. The answer is two hundred and seventy-three. And three of the twelve hold fifty-eight per cent of the work.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get eight questions to ask about every interface, a way to turn the answers into days, and one short sum that tells you which interface has to start first. It isn't always the biggest.

## Part 2 (365 words, about 2.4 min)

### Why the average misleads

**ADA:** An interface is any connection between Maximo and another system. Purchase orders going to finance. Meter readings coming in. A scanner in the stores.

When Maximo seven point six moves to Maximo Application Suite nine point two, each connection has to be looked at, and they don't cost the same.

In our invented list, a typical small one takes about seven days and the largest take sixty-one. An average of the two describes neither.

Averages also hide the reason. If somebody asks why the project needs so long, "ten days each" gives them nothing to discuss. "This one has no test system and nobody can find the source code" gives them something to fix.

### Eight questions

**ADA:** So ask the same eight questions every time. Four are about the technology.

How does the caller sign in? Does the address or the protocol change? Does the message itself change? And is there custom code in the middle?

Then four about everything around it. Queues, order and volume. Files, certificates and network. Whether the partner is ready. And what test evidence you already have.

Each answer gets a number from zero to three. Zero means nothing changes. Three is the hardest case, and it has a written description. For test evidence, zero means automated tests exist. Three means there's nothing at all.

Those descriptions do more work than the numbers. Without them, my two is your three.

Each question also has a weight, and the weights add up to a hundred. Custom code weighs most, at twenty. There's a reason for that. Releases of Maximo Manage nine point two from April 2026 run only on Java 25, and IBM advises you to recompile custom Java and test it thoroughly.

Mapping and partner readiness come next, at fifteen each. The other five get ten.

**CHALLENGER:** Who decided on those weights? They look made up.

**ADA:** They're our proposal, and you should argue with them. If your own results disagree, change them. What matters is that every interface meets the same ruler.

One tip. Have two people score separately, before they talk. When they differ by two points, one of them usually knows something the other doesn't. That conversation is worth the whole exercise.

## Part 3 (328 words, about 2.2 min)

### One interface, start to finish

**ADA:** Let's follow one through. It's invented, like every figure in this film. Handheld scanners in the stores send parts issues to Maximo. They sign in with a password inside the web address, and they call an old path.

Sign-in is a three. Weight ten, so thirty points.

The new address scores twenty, and the mapping thirty. There's one small script, for another twenty. The queue adds ten.

Files and network, thirty. The partner is a three with a weight of fifteen, so forty-five. And there's no test evidence. Thirty more.

That's two hundred and fifteen points, out of a possible three hundred. Call it a score of seventy-two out of a hundred.

Seventy-two lands in the band called large. In our model, large means twenty days for your team and eight for the partner. Those are starting values, and they're invented too. You replace them once you've measured three or four interfaces of your own.

Now the step people forget. What are you going to do with this interface?

Keep the same design, and the days stay as they are. Rebuild it on a new route, and you multiply by one point three. Retire it, and you still pay a fifth, because somebody has to tell the partner, archive the last messages and switch it off.

The scanners get rebuilt. Twenty-eight days, times one point three, is thirty-six point four.

### Add the honest part

**ADA:** Thirty-six point four sounds wonderfully precise. It isn't. Nobody has the specification.

So we add a confidence level. With low confidence, the range runs from seventy per cent of the days to two hundred per cent. Work can run over by far more than it can run short.

For the scanners, that's from about twenty-five days to nearly seventy-three.

Now suppose the vendor answers three questions. Confidence rises to medium, and the top of the range drops from seventy-three days to fifty-five.

Three questions, eighteen days of worry gone. You won't find a cheaper improvement in the plan.

## Part 4 (242 words, about 1.6 min)

### Give the sponsor a range

**ADA:** A single number has a bad habit. The moment you say it, it becomes a promise.

A range starts a conversation. The model uses a well-known method called the three-point estimate. Take the low figure, four times the most likely one, and the high figure. Add them up and divide by six.

For all twelve interfaces, the most likely total is two hundred and seventy-three days. The expected total is two hundred and ninety-two. Add one spread, which is a measure of how uncertain the total is, and you plan for three hundred and ten.

**CHALLENGER:** The sponsor will just pick the lowest number on the page.

**ADA:** They might. So explain what the low number needs: every interface going well, all at once.

And show the other end. If every interface hits its high figure, the total is four hundred and forty-nine. That sounds unlikely until you remember that interfaces often fail together. One late test environment delays them all. If a single cause can do that, name it, next to the number.

You're in good company with this habit. In the United States, the Government Accountability Office published its Cost Estimating and Assessment Guide in March 2020. Risk and sensitivity analysis are among its key steps.

In the United Kingdom, HM Treasury's Green Book guidance on optimism bias, from April 2013, says that estimates tend to be too optimistic, and offers general uplifts to correct them. Neither one gives figures for Maximo.

## Part 5 (196 words, about 1.3 min)

### Who has to start first

**ADA:** Days tell you what it costs. They don't tell you when to begin. For that, stand at the cutover, the week you switch over, and walk backwards.

Take off the weeks for joint testing. Take off the weeks the partner needs before they can start. Take off your own build time. What's left is the latest week you can begin.

In our example, cutover is week twenty-six, with four weeks of joint tests. One interface sends work orders to contractors. The partner needs ten weeks of notice. The build is forty-five and a half team days, and one person gives it four days a week, so twelve weeks.

Twenty-six, minus four, minus ten, minus twelve. Zero.

This interface has to start in week zero. The workbook has a label for that. It says: too late, act now.

The scanners can wait until week seven. A simple email interface can wait until week eighteen.

**CHALLENGER:** Can't we put a second person on it?

**ADA:** Yes, and it helps your half. The build falls to six weeks, and the start moves to week six. The partner still needs ten weeks. You can't hire somebody to make another company's calendar shorter.

## Part 6 (137 words, about 0.9 min)

### Three mistakes

**ADA:** Which brings us to the most common mistake: sorting the plan by size.

The team starts with the biggest interface, because it's frightening. A small one is left for later. Then somebody discovers that its supplier accepts changes twice a year.

Sort by latest start week. And send every partner letter in the first week, including the easy ones.

The second mistake is a score with no reason beside it. Three months later, nobody remembers why the partner was a three. One short line is enough.

The third is counting the same work twice. If you estimate custom Java and scripts in another workbook, each piece of integration code belongs in one file or the other. Never both.

And if an interface comes out as extra large, split it, or give it a plan of its own.

## Part 7 (177 words, about 1.2 min)

### Tomorrow morning

**ADA:** Here's tomorrow morning. Pick three interfaces: one you think is easy, one you think is hard, and one nobody wants to talk about.

Score them with a colleague, separately, then compare. For every low confidence, write one question, with a name and a date.

Then ask each partner how much notice they need. Do that before you calculate anything else.

Later, when four interfaces are finished, put the real days beside the estimate. If every band ran twenty per cent over, change the bands. If one factor explains the gap, change its weight. After that, the model holds your numbers instead of ours.

### Close

**ADA:** The scoring model is a free Excel file, linked in the article on the SCAITECHS website. It has the eight factors, the twelve invented interfaces, and room for forty of yours. You type in the yellow cells. It does the arithmetic.

It can't phone the supplier, though. That one's still yours.

**NARRATION:** Thanks for watching. Every figure in the example was invented, so test the method on your own interfaces before you rely on it.
