# Maximo for Service Providers: How to Assess and Upgrade the Add-On: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1480. Estimated runtime at 150 wpm: 9:52 plus a 20 s end card.

## Part 1 (112 words, about 0.7 min)

### Hook

**NARRATION:** Imagine the phone call. A customer has just signed in to your new system. They're very polite. They'd only like to know why they can see somebody else's jobs.

And while you're looking for an answer, the finance team walks in with an invoice in one hand and a calculator in the other.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The provider and all the figures you'll hear are invented.

If you look after many customers in one Maximo system, an upgrade can break two promises at once. You'll see how to test both, before your customers do it for you.

## Part 2 (199 words, about 1.3 min)

### Two promises

**ADA:** Most Maximo systems serve one organisation. A service provider serves many, often in one database.

So there's a first promise. Customer A never sees the work, the assets or the prices of customer B.

And there's a second. The bill is right. The system works out what each customer pays, from the rules in the agreement.

Break the first, and you have a confidentiality incident. Break the second, and you send wrong invoices to everybody on the same day. An ordinary upgrade plan covers neither.

### From a request to a bill

**ADA:** Maximo for Service Providers is IBM's add-on for this business. Follow one job through it.

A customer asks for something. The agreement says whether that service is included. A response plan chooses the team and the job plan. While the work is recorded, a price schedule calculates the price. Then the prices are collected in a bill batch. People review it, and the customer can approve it. And after that, it goes to the accounting system.

There can be more. Fixed monthly charges, price estimates, billing in another currency, billing for a missed service level. Each one that you use needs its own test. Each one that you don't use is a small holiday.

## Part 3 (245 words, about 1.6 min)

### What we could confirm

**ADA:** In December twenty twenty-six, IBM's public pages show a nine point two line for this add-on, with its own patches.

What we didn't find is a public table with the oldest version that may move directly. So ask IBM for yours in writing. And ask a second question. When your customers' own people sign in, which user tier do they need? You'd rather know that before you count your licences.

### Separation is a setting

**ADA:** Now, the first promise. How does Maximo keep your customers apart?

With configuration. An administrator uses security groups and data restrictions. Your staff see the customers they look after. A customer's staff see the work orders of their own company.

It works. But it isn't a wall in the database. It's a set of rules, and every one of them must survive the upgrade. A custom screen, a script or a report can also go around them.

The article has queries that list those rules, on DB2, ORACLE and SQL SERVER. They only read, and they've been tried on empty tables, not on a real system. Save the lists from the old system, and compare them with the new one.

Every line that's missing is a possible leak.

**CHALLENGER:** And if the two lists are identical, we're safe?

**ADA:** You're ready to start testing. Access also depends on which sites and customers belong to each group, and on who's a member of it. So compare those as well. Then stop reading lists, and try to get in.

## Part 4 (192 words, about 1.3 min)

### Five doors

**ADA:** There are five doors to the same data. Take an account of customer A, and knock on each one.

The screens. Search for something that belongs to customer B. You should find nothing.

The reports. Run every one of them as customer A. Only customer A should appear.

The interfaces. Call the service with the key of customer A, and look at what comes back.

The attachments. This is the one that people forget. Take a saved link to a document of customer B, and open it. The answer should be no.

And the exports. Download a list, and open the file. Don't trust the screen that it came from.

**CHALLENGER:** Our administrator checked all of that last week. Everything looked fine.

**ADA:** I'm sure it did. An administrator sees everything, so the test always looks fine. Use a real account of each type. One for your own staff, one for each kind of customer user.

And there may be a sixth door now. If you give people an AI assistant, it has to follow the same restrictions as the person who's asking. Until you've tested that, treat it as a door that's open.

## Part 5 (300 words, about 2.0 min)

### Bill the same month twice

**ADA:** The second promise is easier to test than you'd think, because you already have the right answers.

Take a month that you've billed. Restore the data, run the billing on the new system, and compare every line with the invoice that went out. But first, disconnect the accounting interface. Nobody wants to receive this invoice twice.

Our invented provider does that for one customer. The fixed fee is four thousand pounds in both systems. Labour is sixty-two hours at thirty-eight pounds. Two thousand, three hundred and fifty-six, in both.

Then materials. They cost one thousand, two hundred and fifty pounds, plus twelve per cent. The customer paid one thousand, four hundred. The new system wants one thousand, five hundred and sixty-eight.

### Twelve per cent, twice

**ADA:** A hundred and sixty-eight pounds too much. Where does it come from?

Years ago, an old version couldn't add the twelve per cent. So somebody wrote a script. Later, the same rule went into the price schedule, where it belongs. And nobody removed the script.

In the old system, the schedule ran last, and simply replaced the script's price. Two rules, one correct answer, and no reason to look.

In the new system, the script ran last. It took a price that already had twelve per cent in it, and added twelve per cent.

So the team removed the script, and kept the rule in the schedule. They billed the month again, and every line agreed.

**CHALLENGER:** We have a lot of customers. We can't do that for all of them.

**ADA:** Then choose the ones that break things. The largest, because an error there costs the most. The one with the most price rules, because rules can conflict. One with another currency. And one whose agreement changed in the middle of the month, because old and new prices meet there.

## Part 6 (235 words, about 1.6 min)

### Bring it, clean it, or split it

**ADA:** How much should you bring with you?

If you bill from recorded work, a good start is to upgrade the add-on, and close the old agreements and rules on the way. You'll have fewer prices to test. But an account manager confirms each one, and you check it against the last three invoices.

You could calculate the bills in the finance system instead. Then you build a new interface, and you compare jobs with invoice lines every month, so that no work is done for free.

And you could give one customer a system of their own. That makes sense when a contract asks for it. It's an expensive answer to "we never tested the restrictions".

### One outage for everybody

**ADA:** One system also means one outage, for all your customers together. Each agreement may have its own service levels and its own notice period. So start that conversation early.

Cut over just after a billing run. Then there's no open batch halfway between two systems.

And stop the clocks on purpose. Agree with each customer how service levels are measured during the outage, and write it down.

Remember the customers who leave, too. In the United Kingdom, the data protection regulator says that a contract with a processor has to cover what happens to personal data when it ends. A copy of your old system is part of that question. Ask your data protection adviser before you keep one.

## Part 7 (197 words, about 1.3 min)

### Signs to look for

**ADA:** A few small signs deserve your attention today.

Somebody corrects the same bill line by hand, every month. That's a rule asking to be found.

A support user got administrator rights "for a short time". Ask how short.

And a customer mentions a site that isn't theirs. Take it seriously. Write down what they saw, and find out how.

### Tomorrow morning

**ADA:** Tomorrow morning, borrow a test account that behaves like a customer. Not yours, and certainly not the administrator's.

Search for another customer. Run one report. Open one saved link to a document. It'll take less time than your coffee, and it tests the system that you have now.

Then ask finance for one month that was billed and paid without complaints. That's your price test, and somebody has already checked the answers.

### Close

**ADA:** The queries, the five doors and the checklist are in the article on the SCAITECHS website.

Your customers share one system, and they should never have to notice. If the upgrade goes well, each of them will believe that they're the only one.

**NARRATION:** Thanks for watching. The provider and its figures were invented. Before you go live, let finance and security take the decision with you.
