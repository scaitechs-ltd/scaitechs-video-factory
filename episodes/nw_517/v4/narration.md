# SQL SERVER 2016 Is Out of Support: Four Ways Forward: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL SERVER = "sequel server". Read at about 150 words a minute.

Spoken words: 1588. Estimated runtime at 150 wpm: 10:35 plus a 20 s end card.

## Part 1 (108 words, about 0.7 min)

### Hook

**NARRATION:** A team pays for security updates for its four old database servers. Months later, a scan finds a fifth. It's inside the badge system, and nobody can buy updates for it alone.

**MEI:** I'm Mei, an AI-generated presenter.

That team is invented, but the date behind the story is real. Support for SQL SERVER 2016 ended on the fourteenth of July 2026.

You'll hear four ways forward, with what each one costs and what it can break. And you'll get an order of work that starts with the servers nobody remembers.

We read Microsoft's pages on the twenty-sixth of December 2026, and we ran none of these steps ourselves.

## Part 2 (213 words, about 1.4 min)

### What really stopped

**MEI:** The software didn't stop. Your databases still run. But three things ended.

New security fixes go only to servers with a paid subscription. An ordinary error won't be repaired. And without the paid updates, Microsoft writes, you can't open a support ticket, even with a support plan.

There's a second date that's easy to miss. Windows Server 2016 leaves support on the twelfth of January 2027. Servers of the same age often run both, the old Windows and the old SQL SERVER. If you repair only the database, half of the problem stays.

### Find them first

**MEI:** So start with a search. SQL SERVER often arrives inside another product: a door system, a scanner, an old report tool. Search the network and the software lists, not only the database administrator's list.

The article has a query to run on each instance that you find. It only reads, and it shows the version, the service pack, the edition, the processors and the databases. We didn't run it, so test it first.

Look closely at the edition and the cores. The edition decides if you can buy security updates. The cores decide the price. The query shows logical processors, and that can be more than the number of cores.

Then decide for each database, not for the whole company.

## Part 3 (298 words, about 2.0 min)

### Way one: upgrade

**MEI:** Way one is an upgrade on your own servers. It's the normal way for databases that stay there, if the supplier supports a newer version.

**CHALLENGER:** Then we take the next version, 2017. That's the smallest step.

**MEI:** It also gives you the least time. SQL SERVER 2017 leaves support on the twelfth of October 2027. SQL SERVER 2022 has until January 2033, and SQL SERVER 2025 until January 2036. You test once, so choose the version that gives you the most years.

### A one-way street

**MEI:** Here's the warning, before you touch anything. An upgrade is a one-way street. A database that the newer version has opened can't go back to 2016.

So build a new server beside the old one. Copy, test, and then switch. The old server is your way back, until users enter new data. An upgrade on the same machine needs less hardware, but it's much harder to undo.

### What stays, what breaks

**MEI:** The good news is the compatibility level. A database keeps its old level after the move, so your queries behave much as before. Raise the level later, as a separate step.

But the level doesn't protect everything. For SQL SERVER 2025, check a few points first.

It needs Windows Server 2019 or later. A direct upgrade also needs Service Pack Three on the old server. Linked servers and replication can fail, because encryption is stricter. So plan a trusted certificate. Full-text search needs its old indexes rebuilt. And there's no Reporting Services 2025, so moving your reports is a task of its own.

Some parts are gone, too: Data Quality Services, Master Data Services and the Web edition. Remove Data Quality Services first, or setup stops an upgrade on the same machine.

And ask your licence partner one question early. Do our licences include the right to the new version?

## Part 4 (295 words, about 2.0 min)

### Way two: buy time

**MEI:** Way two is for systems that can't move in time. You buy Extended Security Updates. They run in three separate years, and the last one ends on the seventeenth of July 2029.

**CHALLENGER:** So we pay, and we're supported again?

**MEI:** No. They buy time, and nothing else. You get critical fixes only, and only if one is needed. They include the latest cumulative update. So if you've installed only security fixes until now, Microsoft advises you to install and test that update when you subscribe. Support covers only problems with the updates themselves, and you need a paid support plan for that.

Waiting saves nothing, either. If you join in January 2027, you also pay for the months since July 2026.

And not everybody can buy them. They're for Standard and Enterprise edition, not for Express, Web or Developer. For test servers, Microsoft offers them free under conditions, if production has the subscription.

You also need active Software Assurance, a subscription licence, or pay-as-you-go billing through Azure. A server outside Azure is normally connected to Azure Arc, a free link to the Azure portal. Put an alert on that connection. After thirty days without contact, the subscription may be cancelled.

### What it costs

**MEI:** And the price? Microsoft's options page speaks of about seventy-five percent of the licence cost, for each year. If that rate stays, three years cost more than two licences. And you still have SQL SERVER 2016.

The copy of the public price page that we could read showed no amount. So your figure is still to confirm, with a written offer.

Licence rules need the same care. For licences by server and user, two Microsoft pages don't agree. Get that answer in writing too.

And if you do buy, put an end date in the plan.

## Part 5 (134 words, about 0.9 min)

### Way three: Azure

**MEI:** Way three fits when the cloud is already your plan. In Azure SQL Database and Azure SQL Managed Instance, Microsoft keeps the engine current, and patches and backups are included.

For Managed Instance, check the update policy. Only the one called "Always-up-to-date" has no fixed end. The policy for version 2022 ends in January 2028. Then Microsoft moves the instance to a newer version.

The other side is a monthly bill, limits on some features, and a dependence on one provider. Some code may have to change.

**CHALLENGER:** But I've read that a virtual machine in Azure gets the security updates free.

**MEI:** That's true for SQL SERVER 2014. It isn't true for 2016. Older guides can mislead you here. If you move the old version as it is, you pay for the updates there too.

## Part 6 (125 words, about 0.8 min)

### Way four: retire it properly

**MEI:** If nobody uses a database, way four ends both the risk and the cost. But "not used" needs evidence. Look at the connections over a full month end. Ask an owner, also about work that runs only once a year. And check the reports that read it.

Then keep what must be kept, before you switch anything off.

A backup file on a disk isn't an archive. Years later, somebody needs a supported SQL SERVER to open it. So export the needed tables to an open format. Or restore the database on a supported server, with read-only access.

Test it, and write down the date when the data may be deleted. Only then switch off the old server. And keep a tested way to bring the data back, because a forgotten user may appear.

## Part 7 (158 words, about 1.1 min)

### Work in this order

**MEI:** Four ways, but one order of work. First, find every instance. Second, protect the exposed ones, this month. Third, retire what nobody uses. Then buy updates only where you must wait. After that, upgrade or move, in groups. And last, close the old servers and the subscriptions.

"Protect" means simple things. No access from the internet. Only the servers that need it may connect, so find out first which ones they are. No shared administrator accounts. The latest update installed, and a restore that was really tested.

This lowers the risk. It doesn't replace the fixes.

Start with servers that hold personal or financial data, and with those that many networks can reach.

The next deadline is the thirteenth of July 2027, the end of the first paid year. If you finish before it, you avoid the second one. The article has an example plan for those months, from January to July. It's an example, not a promise.

## Part 8 (128 words, about 0.9 min)

### The fifth server

**MEI:** What about the fifth server, in the badge system? Our invented team had made its list from the licence contract. This was a free edition, Express, so it wasn't on that list.

They close its network access the same day. They ask the supplier for a supported version, and they upgrade. And from now on, the search covers the network, not only the contracts.

### What AI can do

**MEI:** AI can sort your inventory, and find old syntax in procedures. But it can't know that a database is unused, or what your licence contract says. It may also repeat old rules, such as the free updates in Azure. So ask for a source with a date, and open the page. And don't paste server names, passwords or customer data into an open tool.

## Part 9 (129 words, about 0.9 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Start the search on the network, and include the free editions. Write one line for each database: its owner, and one of the four ways. Then check which servers can be reached from the internet, or from many networks. Protect those first. Find out which servers really need the access, and then close the rest.

### Close

**MEI:** The old version still runs. That's why it's so easy to forget.

The article on the SCAITECHS website has the inventory query, the four ways side by side, the dates of the paid updates, the example plan, and a checklist.

**NARRATION:** Thanks for watching. The team and its five servers were invented. This is general information. Get prices and licence rights in writing, and test every step outside production first.
