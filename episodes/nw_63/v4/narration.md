# Integrating MRI Evolution With Finance and HR Systems: Decide Who Owns Each Field: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); HR = "H R"; IT = "I T"; VAT = "V A T"; API = "A P I". Read at about 150 words a minute.

Spoken words: 1410. Estimated runtime at 150 wpm: 9:24 plus a 20 s end card.

## Part 1: Hook (100 words, about 0.7 min)

### Hook

**NARRATION:** Eleven people had left the company. Their logins were blocked, exactly as they should be. And thirty-seven open maintenance jobs were still waiting for them to turn up.

**MEI:** I'm Mei, an AI-generated presenter. This is general information, not advice, and the sources are in the article.

That company is invented, and we'll stay with it for the whole film. It wants to connect MRI Evolution to its finance system and its HR system.

You'll get one rule for ownership, four messages for the money, a very short list for people's data, and a monthly check that proves nothing was lost.

## Part 2: One field, one owner (247 words, about 1.6 min)

### The rule

**MEI:** Evolution knows the job. Finance knows the money. HR knows the person. Trouble starts when a field lives in two of them, and both can change it.

So here's the rule. One system creates and changes a field. All the others only read it. If a value is wrong, you correct it in the owner, and wait for the interface. You never correct the copy.

It sounds strict. It's much kinder than two departments arguing about a cost code in April.

### The field table

**MEI:** Before anyone says the letters A P I, agree a table. For each field: who owns it, where the copy goes, and who decides a change.

Some rows are easy. Finance owns the supplier's name, the cost codes and the tax. HR owns the person's name, their employer and their leaving date. Evolution owns the receipt of work, because it knows whether the job was done.

Three rows have no natural owner. The link between a building and a cost centre. The order number and its lines. And trade skills with their certificates. Settle those three in one meeting, with everyone in the room, and write down the date. If you skip the meeting, the interface decides for you, and the last update wins.

And two kinds of field go nowhere at all. Supplier bank details stay in finance. Fraudsters often try to change them, and a helpdesk isn't built to check such a request. Pay rates and reasons for absence stay with HR or payroll.

## Part 3: What is documented (163 words, about 1.1 min)

### Questions for MRI

**MEI:** What does the product offer? In December 2026, we found no public description of a ready connector for your finance or HR system. Treat that as a set of questions, not as a problem.

What is public, in MRI's public sector listing and user guide, is a set of routes. Import from files. Export of grids. A workflow module that can export X M L, a structured text format. Web services of four types. And Agora, an event hub that moves data between MRI systems.

For each one, ask which records it covers. Orders? Receipts? People? And ask early where you can test, because the listing says there's no A P I sandbox.

One setting to check before you design anything. From release six point two, in MRI's release notes, a preference can create a purchase order automatically when a task changes to a chosen status. If that's on, and your interface also raises orders, you may find that you've ordered two boilers.

## Part 4: Four messages for the money (219 words, about 1.5 min)

### Reference, order, receipt, status

**MEI:** You don't need to copy the whole ledger. Four small messages cover most cases. In our example, orders start in Evolution.

First, reference data. Suppliers and cost codes go from finance to Evolution. An order with a closed cost code fails in finance, hours after the engineer has gone home.

Second, the order goes to finance, with a number that both systems keep. Never match on supplier and amount.

Third, the receipt. Somebody confirms that the work was done. This is the most valuable message of the four. If it doesn't arrive, the supplier will certainly call you.

Fourth, the status comes back. Paid or rejected, with a date. One word, and the helpdesk can answer that call without seeing the ledger.

**CHALLENGER:** What if our orders start in finance?

**MEI:** Then the second message turns round. Both designs work. A mixture doesn't.

### Tax

**MEI:** Leave tax to finance. For the UK, the source is V A T Notice seven hundred stroke twenty-two, on gov dot U K. It explains digital links between programs. It says that typing figures again, or copy and paste, isn't a digital link. It also says that no digital link is needed from software that isn't used to keep the V A T account. Ask your finance team which side of that line your maintenance system is on.

## Part 5: Very little from HR (321 words, about 2.1 min)

### The short list

**MEI:** HR holds the most sensitive data in the organisation, and a maintenance system needs very little of it. A name. A work contact. A team or trade. A start date and a leaving date.

Two things need care. Certificates, with their expiry dates. And whether someone is available, without the reason.

It never needs pay, a home address, the reason for an absence, or a disciplinary record. If somebody asks for those "just in case", the answer is no.

In the UK, data protection law calls this data minimisation. Personal data should be adequate, relevant, and limited to what the purpose needs. The regulator publishes guidance on it. That regulator has a new name: the Information Commission replaced the Information Commissioner's Office on the thirtieth of September 2026. In December 2026, its page on employment records is marked as under review, so ask your data protection officer to look at your field list, not only at the project plan.

### The last day

**MEI:** Now, our eleven leavers. The company had two hundred and forty active engineer accounts. HR told IT about each leaver, and IT blocked the login. Everyone thought it was done. Nobody told the maintenance team.

So plan the whole last day. HR records the date. The sign-in is blocked. The open jobs go to the team. The approval rights go to a deputy. And the person's name stays on past work, because a statutory record may need to show who did the test. Agree how long you keep it with your data protection officer.

Our company now runs one report a week: active engineers with a leaving date in the past, and their open jobs. The team clears it every Monday.

And don't forget contractors. Many of your engineers aren't in your HR system at all, because another company employs them. Decide who creates and removes their accounts. A supplier list with an end date for each person is better than nothing.

## Part 6: Prove that nothing was lost (165 words, about 1.1 min)

### Four hundred and twelve orders

**MEI:** Interfaces fail quietly. So once a month, count.

In our invented month, Evolution approved 412 orders, worth £286,400. Finance received 409, worth £284,150. Three orders are missing, worth £2,250.

Two were rejected, because their cost code was closed: £1,400. One was approved after the last run, and is still waiting: £850. That's the full £2,250.

**CHALLENGER:** So the check failed. The numbers don't match.

**MEI:** The check passed. The target isn't zero difference. It's zero unexplained difference.

Look the other way too: orders that finance has, and Evolution has never seen. That often means someone raised an order directly in finance, outside the agreed process.

### Two alarms

**MEI:** Now, how fast do you hear about one failed order? With a daily alert, after a day. With only the monthly check, up to thirty-one days. If you wait for the supplier to complain, about sixty, in our example.

Use the alert and the monthly check together. The alert finds the single failure. The monthly check finds the failure of the alert.

## Part 7: Tomorrow morning (195 words, about 1.3 min)

### The order of work

**MEI:** Build it in a calm order. Two weeks for the field table, and get it signed. Two weeks for written answers from MRI. Then send reference data only. Then orders and receipts, for one contract, with a check every day. In week ten, one full month-end with finance. After that, widen it. People data can run beside this. It's an example for a mid-size organisation, and your supplier's answers may change it.

### Before you go live

**MEI:** The mistakes are easy to name. Sending the same message twice, and getting two orders. An error that lands in a log, where no human ever goes. An integration account that can do everything, when it needs to do one job.

### What to do, and close

**MEI:** Tomorrow morning, ask for two lists. Your active engineers in Evolution, and your leavers from HR. Compare them. It needs no interface, no budget and no project board.

Then book the meeting for the three fields without an owner.

The article on the Sky Tecks website has the field table as a workbook, with room for your decision and a name.

**NARRATION:** Thanks for watching. The company and its figures were invented. Please confirm the supported routes with MRI, for your own release.
