# Asset Investment Planning in Maximo Application Suite 9.2: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1365. Estimated runtime at 150 wpm: 9:06 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** Six projects are asking for money. You can say yes or no to each one. That gives sixty-four possible plans.

Now make it thirty projects. You have more than a billion.

And somebody is hoping to settle it in one meeting, before lunch.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see what IBM's planning tool gained in version nine point two. Then we'll work through six projects by hand, so that you can defend a plan, with or without the tool.

## Part 2 (244 words, about 1.6 min)

### The question behind the tool

**MARK:** You know the meeting. Engineers bring a list of assets to replace. Finance brings a number that's too small. And the loudest person often wins.

Asset investment planning swaps volume for method. It asks one question: which set of projects removes the most risk for the money we have?

Then it keeps the reasons, so that you can explain the choice a year later.

IBM's tool is called Maximo Asset Investment Planning. It's an add-on to Maximo Manage, the maintenance application, and it needs Maximo Optimizer as well. The nine point two version came out on the twenty-fifth of June 2026.

### What changed

**MARK:** The big change is that the plan no longer stops at a chart.

You compare several scenarios. You publish the one you choose to one global investment plan. You create work orders from it. And when the facts change, you optimise again.

Smaller changes help too. You can add a large group of assets with a saved Maximo query. The calculation runs in the background while you work. And it checks for missing data before the run, not after it.

Finance can now set inflation, discount and investment rates separately. That may be the first feature in maintenance software that makes an accountant smile.

**CHALLENGER:** So we install it, and it tells us what to buy?

**MARK:** It tells you what follows from your estimates. If nobody has agreed what a failure would cost, the tool will turn a guess into a very elegant guess.

## Part 3 (157 words, about 1.0 min)

### Three words

**MARK:** So let's agree on three words.

Probability of failure is the chance that an asset fails in one year.

Consequence is what that failure costs, in money: the repair, the lost service, the damage, the cleaning up.

Risk is the first multiplied by the second. A twenty per cent chance of losing five hundred and twenty-five thousand is a risk of a hundred and five thousand a year.

A new asset can fail too. So the benefit of a project is the risk before, minus the risk after.

### Some work is not in the contest

**MARK:** One rule comes before any formula. Safety, legal duties and urgent repairs don't compete with a more efficient fan.

Fund that work first, and show it as a separate line. If you put a safety task into a ranking, one day it will come last.

A formula doesn't decide what's safe. A competent person does. And a low score is never a reason to delay work that protects people.

## Part 4 (321 words, about 2.1 min)

### Six projects, one budget

**MARK:** Now the worked example. It's invented, it covers one year, and it ignores inflation. All amounts are in thousands.

After the mandatory work, you have five hundred to spend. Six projects ask for nine hundred.

Keep an eye on four of them.

The pump set costs a hundred and twenty and removes fifty of risk a year.

The chiller costs two hundred and fifty and removes eighty-four.

The switchboard costs a hundred and eighty and removes seventy-two.

And the boiler controls cost sixty and remove twenty-four.

The other two are a fan system and a roof section.

Look at the switchboard. Its chance of failure is only ten per cent, the lowest of all six. A plan based on condition alone would put it last.

But if it fails, it costs nine hundred. So it comes second in risk removed. Quiet assets can be expensive ones.

### The usual ranking

**MARK:** Most teams divide the risk removed by the cost, and work down the list.

That gives you the pumps, the switchboard and the boiler controls. You've spent three hundred and sixty.

The chiller is next, but it doesn't fit in what's left. So you skip it and take the fans.

The plan costs four hundred and fifty, and the risk it removes is a hundred and seventy-six a year. Perfectly respectable.

### The whole mix

**MARK:** Now test every combination. The best one is the chiller, the switchboard and the boiler controls. It costs four hundred and ninety, and it removes a hundred and eighty.

**CHALLENGER:** All that work for four more?

**MARK:** Fair. On its own, it's hardly worth the coffee. The value is in the next question. What if the budget were five hundred and fifty?

Now you can afford the pumps, the chiller and the switchboard. Risk removed: two hundred and six.

That's ten per cent more money for fourteen per cent more benefit. A finance director can use that sentence. A ranked list never gives it to you.

## Part 5 (189 words, about 1.3 min)

### How fragile is the answer?

**MARK:** Before you celebrate, push the plan and see if it falls over.

Suppose a chiller failure would cost four hundred and fifty, not five hundred and twenty-five. That's one estimate, about fourteen per cent lower.

The chiller now removes seventy-two, not eighty-four. Our clever mix drops to a hundred and sixty-eight. And the simple ranking, with a hundred and seventy-six, becomes the better plan.

In our invented story, the board had already approved the chiller. Nobody had told them that the choice rested on one number.

So beside each plan, write the two or three estimates that could change it, and the name of the person who checked them.

### Three groups

**MARK:** Then sort the projects by how sure you are. In the article, we test three budgets: four hundred, five hundred and five hundred and fifty.

The switchboard is in the best plan every time. Start its preparation.

The roof is in none of them. Review it next year.

The other four come and go with the budget, or with one estimate. That's where the meeting should spend its time. Not on the roof, however passionately somebody feels about the roof.

## Part 6 (242 words, about 1.6 min)

### Check your own data

**MARK:** A planning tool uses what Maximo already knows. So find out what it knows.

How many operating assets have no installation date? How many have no replacement cost? The article has a read-only query that counts both, site by site.

A hands-on post on the IBM Community says those two fields come first.

In our judgement, the best use of your first effort is the consequence of failure. You won't find it in a database. You'll find it in a workshop with operations and finance.

And don't collect everything. Start with the class of asset that costs most to replace. A hundred assets with honest data are better than ten thousand with default values.

### Before you sign

**MARK:** There are questions for IBM too. The nine point one licensing document asks for user licences in AppPoints, the suite's licence units, at the Limited, Base or Premium tier. Ask whether nine point two is the same, and what Optimizer adds.

**CHALLENGER:** And does buying it make us conform to the asset management standard?

**MARK:** No. That standard is ISO fifty-five thousand and one, from the International Organization for Standardization. The current edition is from 2024, and it's voluntary unless a contract or a regulator asks for it.

No tool makes you conform. But a recorded reason for every decision can be useful evidence.

One more warning, from that same hands-on post. The result is a year, not a date. You still have to plan the crews and the shutdowns.

## Part 7 (119 words, about 0.8 min)

### Tomorrow morning

**MARK:** So, tomorrow morning, take six real projects. Just six.

Write down the cost, the chance of failure before and after, and the consequence. Put the mandatory work on its own line first.

For a list that short, a spreadsheet is enough. The one on the Sky Tecks website holds this example, and you type one or zero beside each project. There's also a short script that tests every mix for you.

Then, if you ask for a demonstration, ask for it with your six projects, not the vendor's data. If the tool disagrees with your spreadsheet, the explanation will teach you a lot about both.

**NARRATION:** Thanks for watching. The loudest person may still be right. Now you can check.
