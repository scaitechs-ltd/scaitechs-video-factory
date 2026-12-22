# Azure and AWS Cost Control for Maximo Application Suite: A Monthly Routine: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ROSA = "Rosa". Read at about 150 words a minute.

Spoken words: 1366. Estimated runtime at 150 wpm: 9:06 plus a 20 s end card.

## Part 1 (101 words, about 0.7 min)

### Hook

**NARRATION:** Signing up for a discount can be one of the more expensive things you do to a cloud bill.

A long commitment gives you a lower price, because you promise to keep paying. Sign it before you tidy up, and you've promised to pay for the mess as well. At a very attractive rate.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not financial advice, and the sources are in the article.

You'll get five moves in the right order, a worked example with real arithmetic, and a routine for Maximo Application Suite that takes about two hours a month.

## Part 2 (151 words, about 1.0 min)

### After the project has gone

**MARK:** During the project, somebody watches every machine. Six months later, that somebody is on another project.

The rehearsal cluster still runs. Old disks have no owner. The logs keep a year of detail that nobody reads. And the bill arrives, once a month, as one large number.

Let's take an invented estate and follow it through. The bill is fifteen thousand a month, in any currency you like.

Seven production workers cost five thousand one hundred and ten. A worker is one of the machines in the OpenShift cluster, the platform that runs the suite. Six test workers cost four thousand three hundred and eighty. Databases, storage, logs and network make up the rest.

Look at the first two numbers. Test costs eighty-six per cent of production, and people use it for about sixty hours a week. At three in the morning it's wide awake, waiting for a tester who's asleep.

## Part 3 (182 words, about 1.2 min)

### Label, then delete

**MARK:** Five moves. Label, delete, schedule, shrink, commit. The order is the whole trick.

Label first. Three labels are enough: environment, component and owner. With those, you can ask a very good question. Which test resources have no owner?

Each cloud has a small catch. On AWS, a label appears in the cost reports only after you activate it for costs. On Azure Red Hat OpenShift, one resource group is managed for you by Microsoft and Red Hat, so read the support policy before you label things in there.

Next, delete what nobody uses. Start with disks. When somebody removes a cluster, its disks can stay behind, and an idle disk costs the same as a busy one.

**CHALLENGER:** So I list the unattached disks and delete them?

**MARK:** List them, yes. Then slow down. If the test cluster is switched off, all its disks look unused. And one of them may be the only copy of something.

Read the label. Ask the owner. Take a snapshot, wait for an agreed time, and then delete. In our example, that tidying saves three hundred a month.

## Part 4 (361 words, about 2.4 min)

### Switch off the night

**MARK:** Now the big one. The test system sleeps at night, so why not the machines?

Because the platform sets a floor. A cluster that you manage yourself can hibernate completely, for up to ninety days, but all its machines stop together. Red Hat attaches conditions, including a backup first and up to forty-five minutes for the restart. That's lovely for a training cluster that sleeps for weeks. It's not so lovely for a test system that people need at eight every morning.

On ROSA, Red Hat's managed OpenShift on AWS, the type with hosted control planes needs at least two ordinary workers that stay on. On the standard Azure type, our working figure is three. Confirm that one in Microsoft's support policy. Those are the rules as they stood in December 2026.

Back to our invented estate. Six test workers. Three stay on. The other three run twelve hours a day, for twenty-two working days.

The old cost was four thousand three hundred and eighty. The new one is two thousand nine hundred and eighty-two. The saving is one thousand three hundred and ninety-eight a month.

**CHALLENGER:** That's about a third. The system's only used for a third of the time. Shouldn't we save two thirds?

**MARK:** That's what people often expect, and it's how the promise ends up in a presentation. The three workers that must stay on explain the difference. Thirty-two per cent is still good money. But promise thirty-two, not seventy.

### The weekend it cost

**MARK:** Before you automate it, another invented story.

A team scaled its test cluster down every Friday at seven in the evening. One Friday, a database upgrade rehearsal was still running, on one of the workers that was about to disappear. The schedule did exactly what it was told, and it cost the team a weekend.

So keep DB2 and MongoDB on the workers that never stop. Give people a simple way to say "keep it on tonight". Start the machines early. An hour is a reasonable first guess, and then you measure. And expect some pods, the running pieces of the suite, to wait at night because there's no room. Silence those alerts for test, outside working hours only.

## Part 5 (140 words, about 0.9 min)

### Shrink with evidence

**MARK:** The fourth move is to shrink what's too large.

Every pod reserves capacity. If it reserves far more than it uses, you pay for empty space, like booking a coach to take four people to lunch.

OpenShift can show you both numbers, reserved and really used, and the queries are in the article. Look at the busiest hour of month-end, not at a quiet Tuesday afternoon.

Then change one thing at a time. And keep enough room to lose a machine. That capacity looks idle, right up to the day you need it.

Two more places to look. Logs are often charged by volume, so agree a shorter life for the debug logs, together with your security team. In our example, that's two hundred and fifty a month. And be careful with storage. It can usually grow, but not shrink.

## Part 6 (270 words, about 1.8 min)

### Now you may sign

**MARK:** Only now, the commitment.

Say the discount is thirty-five per cent. That's our example, not an offer. You pay sixty-five per cent of the price, for every hour of the month, whether the machine runs or not. So it's worth it only if the machine runs for more than sixty-five per cent of the time. That's about four hundred and seventy-five hours out of seven hundred and thirty.

Production runs all the time. Commit, once the size is stable. The three test workers that stay on also qualify, after three steady months. The three that sleep at night run two hundred and sixty-four hours. Never commit those.

Committing the seven production workers saves one thousand seven hundred and eighty-nine a month.

Add up the four savings, and it's three thousand seven hundred and thirty-seven. The bill goes from fifteen thousand to eleven thousand two hundred and sixty-three, about a quarter less. And a little more than half of that needed no new contract at all.

### Two hours a month

**MARK:** To keep it that way, hold one meeting a month, with the same four questions.

Compare this month with the last one, and with the budget. Explain every change above ten per cent. Decide on three actions at most, each with an owner. And check whether last month's actions really worked. That last question is the one everybody skips.

**CHALLENGER:** We already have a budget alert. Isn't that enough?

**MARK:** An alert informs you. It doesn't stop the spending. It's a smoke alarm, not a fire brigade. Set it at eighty and a hundred per cent of the forecast, and give it to someone who'll get up.

## Part 7 (161 words, about 1.1 min)

### Tomorrow morning

**MARK:** Tomorrow morning, ask for two lists. The disks that are attached to nothing, and the environments that have no owner. The commands for the disks only read, and they're in the article.

Then give every rehearsal environment an end date. Most of them were temporary. Nobody told them.

And if somebody brings you a three-year discount to sign this week, thank them, and ask for three stable months first.

### Close

**MARK:** One cost isn't on any cloud bill: the AppPoints, the licence units of the suite. Review them in the same meeting.

Label, delete, schedule, shrink. Then commit. In that order, the discount works for you, and not for the mess.

The workbook, with the schedule, the commitment sum and the monthly tracker, is with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The figures were invented and the platform rules were checked in December 2026. Both prices and rules change, so look at your own contract and the current support policy.
