# Cognos or Power BI for Maximo and CAFM: The Five-Year Decision: narration

Presenter: Mei (AI-generated presenter). Challenger: placeholder `[CHALLENGER]` voice. Read at about 150 words a minute.
Pronunciation: CAFM = "CAF-M"; SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL SERVER = "sequel server"; PPM = "P P M"; BIRT = "birt".
Speakable numbers only; the same words appear in scenecues.md. Parts follow the old SSML split (about 2 minutes each).

## Part 1 (0:00.0 start, about 312 words, 125 s)

### 0. Hook

**MEI:** On the first of April twenty twenty-five, Microsoft raised Power BI Pro from ten to fourteen dollars per user per month. Give it to four hundred frontline viewers, and that's sixty-seven thousand dollars a year, just to look at charts. Today, how to choose a reporting platform for maintenance data with real prices on the table, five years in view, and the questions a vendor demo never gets round to.

### 0B. What you'll get

**MEI:** I'm Mei, an AI-generated presenter for data and reporting. Six stops. What you're really choosing between. The two contenders, briefly. The road from Maximo to a report. Five years of money, with the arithmetic shown. One contractor pack built on both platforms. And why paper output still swings this decision.

### 1. What you're really choosing

**MEI:** Every vendor demo ends with a beautiful chart filtered by site, and an export to PDF. Both platforms will do that on day one, on a tidy sample of data, in front of an impressed room. That's precisely why the demo tells you nothing. What separates them is everything around the chart. Which copy of the data does it read, and who keeps that copy healthy? Who designs the model, and who is allowed to change it? How does a report reach a contractor who isn't on your network? What does the whole thing cost in year five, not year one? And when your best report writer resigns, how long does it take to hire the next one? Maximo adds one more complication. On one side, IBM's own suite, where Cognos is the reporting platform that comes up in every Maximo conversation. On the other, the rest of the company, where finance already builds its board pack in Power BI and everyone has a Microsoft account. Maintenance is in the middle, and both camps expect it to join them.

**[CHALLENGER]:** So which one wins?

**MEI:** That depends on numbers you can collect this month. And by the end, you'll have a one-line test that tells you at how many readers a capacity licence beats paying per person.

## Part 2 (2:04.8 start, about 385 words, 154 s)

### 2. The two contenders

**MEI:** Cognos grew up in enterprise reporting. Its strength is the authored report, laid out to the millimetre, sitting on a governed model, and sent on a schedule to many recipients, each getting only their slice. It runs on your own servers, in containers, or as IBM's cloud service. IBM documents that from Maximo Manage nine you can bring your own Cognos Analytics twelve licence. Inside Maximo Application Suite, practitioners report a small number of included authors and a heavy platform footprint, as we saw in the previous episode. Power BI grew up in self-service analysis, and it comes in five parts. Desktop is where models and interactive reports are made. The cloud service is where they're shared and secured. Paginated reports handle fixed-layout documents. Report Server hosts reports on your own premises. And the gateway lets the cloud reach databases behind your firewall. You pay either per person, with Pro or Premium Per User, or for a block of capacity in Microsoft Fabric. Here are the numbers, from Microsoft's own announcement. Since the first of April twenty twenty-five, Pro costs fourteen dollars per user per month, up from ten, and Premium Per User costs twenty-four, up from twenty. Enterprise agreements already signed kept the old price until renewal. And Microsoft's rule is that people with free licences can only open content hosted on F sixty-four or P one capacity, or larger.

**[CHALLENGER]:** Doesn't the AI assistant change the picture?

**MEI:** Less than the brochures suggest. Both platforms now have assistants that write queries and suggest visuals, and Copilot in Power BI depends on capacity and tenant settings. An assistant pointed at a messy model produces confident nonsense faster. Pointed at a clean, documented model, it saves real time. Either way, the model comes first. One more Cognos detail, from an IBM Community explanation of the entitlement. The Cognos included with the suite is limited to Maximo data, and only up to three administrative users can build dashboards and content. Join finance or telemetry data, and you need full Cognos licences: an administrator, plus explorer or user licences for the people who read. So the included Cognos can't do the job Cognos does best, which is joining Maximo with the rest of the business. If that's your plan, price the full licence, or the five-year sheet flatters Cognos.

## Part 3 (4:38.8 start, about 280 words, 112 s)

### 3. The road to the data

**MEI:** Both tools can connect straight to the production database, whether it's D B two, Oracle or sequel server. That's a trap. A busy dashboard fires dozens of queries per click, and the people who feel it are the planners trying to save work orders at nine on a Monday. So build a road. A replica, or a warehouse loaded overnight. On top of it, a handful of plain views that the database team owns, so the report builders never touch raw tables. Then a star: one table of work orders, one of status changes, and lookups for asset, location, date and supplier. Resolve status synonyms in the views. Otherwise the one site that invented its own finished status vanishes from every completion figure. One more piece of the road, specific to Power BI in the cloud. Your replica sits inside your network, so the service reaches it through a gateway installed on a server you look after. That gateway needs an owner, patching and a second machine for resilience, because when it stops, every scheduled refresh fails at once. If your security team won't allow that route, Report Server on premises is the alternative, with a different feature set. Cognos, if it runs inside your network, avoids the question altogether.

**[CHALLENGER]:** How do I show the backlog as it stood last month? The views only know today.

**MEI:** You can't get yesterday from today's status. Either copy the open work orders into a snapshot table every night, or rebuild history from the status change records. And stamp every page with the time its data was taken. Half the arguments about which number is right are really about which night it was loaded.

## Part 4 (6:30.8 start, about 303 words, 121 s)

### 4. Five years of money

**MEI:** Licences are only one line of the cost. Put five years on one sheet: people who build reports, people who read them, servers or cloud capacity, the gateway or the network route, training and hiring, and the licences you've already paid for. Take a synthetic estate with forty people building reports and four hundred engineers and supervisors reading them. Put all four hundred and forty on Pro at fourteen dollars, for sixty months, and the list price comes to about three hundred and seventy thousand dollars. The readers alone account for about three hundred and thirty-six thousand of that. Which raises the capacity question. There's a one-line test. Divide your monthly capacity quote by fourteen. The answer is the number of readers at which capacity becomes cheaper than per-person licences. If a quote came in at five thousand dollars a month, purely as an illustration, the crossover is about three hundred and fifty-seven readers. Ask for a real quote, because region, term and your agreement all move it. And remember the readers still need somewhere to open reports: capacity changes who pays, not who must be set up. Two budget surprises turn up in almost every project. The first: we already have Power BI, it's in our Microsoft licences. Office staff may well have it, but the four hundred engineers usually don't. The second: Cognos comes with Maximo. The included roles may not cover the authors you planned, and someone still has to host the platform. And put people on the sheet too. Power BI developers are easy to find. Experienced Cognos authors are fewer, though very good. If your reporting would stop when one person leaves, that's a risk with a price. Write it down as a line in the five-year sheet, with the cost of a contractor to cover the gap.

## Part 5 (8:32.0 start, about 250 words, 100 s)

### 5. One pack, two builds

**MEI:** Now a synthetic requirement, built on both. Each region gets an interactive view of planned maintenance compliance, reactive response times and backlog, by contractor. And every contractor gets a monthly PDF showing only their own work. Before either build starts, the metric definitions are written down and signed by the people who'll be judged on them: what counts as due, what counts as on time, and which work is excluded. On Power BI, each signed definition becomes a measure. The subtle part is dates. A work order carries a reported date, a target date and a finish date, but the calendar can only follow one of them by default. So each measure names its date explicitly with use relationship. Contractors see only their own rows through row-level security, and their monthly PDF is a paginated report on the same model, sent by subscription with a supplier parameter. On Cognos, the definitions live as calculations in a data module, contractor access is controlled by data security, and the monthly packs are one authored report, burst by supplier. Bursting is something Cognos has done well for a very long time. And when the two builds disagree? Look for the definition first. Did one build put work into months by target date and the other by finish date? Did one leave cancelled jobs in? Did one count child tasks as separate jobs? Then compare the two lists job by job, not percentage against percentage, because two different errors can produce the same headline.

## Part 6 (10:12.0 start, about 321 words, 128 s)

### 6. Paper still matters

**MEI:** Maintenance runs on documents: contractor packs, committee papers, insurer returns, audit evidence. Paper, or at least PDF, quietly decides many platform choices. On Cognos, a scheduled document sent to a list is central to the product. On Power BI, it's split across two tools, interactive reports and paginated ones, both delivered by subscription, and some subscription options depend on your licence or capacity. So count your current estate. In our synthetic one, forty-two percent of reports were PDFs to a distribution list. When it's more than about a third, weight distribution heavily in the decision. A synthetic airport with several hundred burst packs a month to contractors, committees and insurers kept Cognos for distribution, and allowed Power BI for executive dashboards on the same warehouse, with one dictionary of definitions for both. Two tools can coexist, as long as one number has one definition. And here's the way out if the scores are close. Build the warehouse and the dictionary of signed definitions first. They outlast any tool. Put either platform on top, and if you change your mind in three years, you rebuild reports, not data. Nothing converts reports between the two faithfully, so plan any move as a rebuild, audience by audience, so no meeting ever sees two different numbers for the same thing.

### 7. Close

**MEI:** Here is the decision in four lines. Judge the platforms on data, ownership, distribution and five-year cost, not on the demo. Use the twenty twenty-five prices, and divide your capacity quote by fourteen. Put both behind a replica or warehouse with signed definitions. And count your PDFs before you choose. The article on the Sky Tecks website has the cost sheet, the measure examples and a decision checklist. Next, the move itself: taking BIRT reports to Power BI, and the security that can disappear on the way.

**MEI:** Thanks for watching. The presenter and voice are AI-generated. Prices change: check them on the day you decide.


**Total:** 1851 spoken words, about 12:20.4 of speech, 12:44.6 with chapter wipes and the 20 s end card (cap 15:00).
