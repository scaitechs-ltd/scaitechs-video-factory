---
title: NT_20 scene cues v4.0 (Visual Standard v3 engine, rewrite of 22 Dec 2026)
clearance: public
source: narration.md in this folder (narration below is identical, word for word)
author: Flavio Negri
presenter: Mei (AI-generated presenter, labelled as AI on screen)
method: "Written from the compact source with tools/build.py; est times at 150 wpm; checked with the pre-gate in this folder's review.md. Engine gate tools/gate_v3.py runs only after narration is recorded and rendered."
---

# Cognos or Power BI for Maximo and CAFM: The Five-Year Decision

**Series:** Reporting and analytics. No episode numbers on screen. **Presenter:** Mei (AI-generated, labelled on screen; no face). **Challenger:** placeholder voice `[CHALLENGER]`, name not approved.
**Accent colour:** Maximo blue #1F5FBF, Power BI yellow #F2C811 (outline only, no logos), cost red #C62828. **Episode identity (must differ from siblings):** "a five-year cost ledger; hero diagram = a stacked five-year cost bar that grows as each cost line is named, beside a break-even line for capacity". **Opening:** "cold open as live arithmetic: a price tag flips 10 to 14 on B-roll, then a receipt prints the multiplication to 67,200"
**Structure (own to this episode, see ../VARIETY.md):** opening type Receipt arithmetic; hero visual: the stacked five-year cost bar beside a capacity break-even line; chapter card: ledger line: a ruled line draws and the chapter number is posted as a ledger entry; intro title with the AI label, kinetic 'N stops', roadmap (no presenter shot); chapter openers QAPAKK (P photo, K kinetic then photo, Q presenter PiP over photo, A presenter then photo), close: kinetic line, then PiP recap slide, then presenter, then end card; running device: the five-year ledger bar returns; the cost line from this chapter stacks on and the running total updates.
**Format:** 16:9 master 1920x1080, long format. Product names in full; DB2, ORACLE, SQL SERVER in capitals on screen; Microsoft product names as Microsoft writes them ("SQL Server Reporting Services": open house-style decision).

## How to read this file

- Same conventions as MAS92_Ep00_SceneCues_v3.1: cues in `[[...]]` on their own line, stripped before TTS; a scene lasts until the next scene cue; `[[+ ...]]` is a build step aligned to the next word; data payloads in the YAML block at the end, keyed by scene id.
- Asset policy: Pexels, Pixabay or Unsplash only, logged in assets/manifest.csv; no logos, no recognisable people, no real client sites, no AI images imitating product screens. Simulated product screens are drawn by the engine and labelled "Simulated screen". Every scenario number carries the tag "Synthetic example".
- Every scene carries `family=drawn|photo|slide` (addendum 22 Dec 01:40): drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns, with a `stock` search query and a drawn `fallback`; slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; chapter wipes are furniture and not counted.
- `est` is an estimate at 150 words a minute; the engine re-times every scene against the recorded narration.

## Notes for the illustrator and the render

- Fix applied: dated Power BI prices (Pro $14, PPU $24 per user per month from 1 Apr 2025, verified on Microsoft's Fabric community announcement, posted 12 Nov 2024, page modified 30 Apr 2026; old prices $10/$20 per The Register, 2 Apr 2025). F64/P1 free-viewer rule kept as Microsoft guidance. No capacity price is quoted as fact: the break-even uses an illustrative quote.
- House style: version 1's "DB2, Oracle or SQL SERVER" replaced; DB2, ORACLE, SQL SERVER in capitals on screen.
- Shorts and reels (short/, reel/) must be re-cut from this script later.
- Arithmetic: 400 x 14 x 12 = 67,200; 440 x 14 x 60 = 369,600; 400 x 14 x 60 = 336,000; 5,000 / 14 = 357.

---

## 0. Hook

[[T01 hook_burst | id=S01 | family=photo | text="$10 became $14." | broll="Real B-roll (stock clip) with drawn overlay: a price tag on a shelf edge flips from 10 to 14; a counter multiplies by 400 people and 12 months and lands on 67,200" | kw="price tag shelf close up; price label change" | motion="drawn plate push-in from frame 1; words punch in" | beats=0.8;1.8;2.8;3.8 | sfx=whoosh | stock="price tag shelf close up" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | opening_style="receipt: price tag flip on a shelf edge" | est="0:00.0-0:08.4 (8 s)"]]
**MEI:** On the first of April twenty twenty-five, Microsoft raised Power BI Pro from ten to fourteen dollars per user per month.
[[T08 metric | id=S02 | family=slide | text="400 x $14 x 12 = $67,200" | motion="v1 receipt slide: each factor prints as a line, the total rolls up" | beats=1.0;2.0;3.0;4.0 | est="0:08.4-0:16.0 (8 s)"]]
Give it to four hundred frontline viewers, and that's sixty-seven thousand dollars a year, just to look at charts.
[[TS title_slide | id=S03 | family=drawn | lower_third="Mei, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Cognos or Power BI: the five-year decision" | motion="title elements slide in staggered 0.1 s" | beats=1.0;2.0 | series="Reporting and analytics" | subtitle="Choosing a reporting platform for Maximo and CAFM" | layout_hint="title holds while the presenter introduces herself; AI-presenter label under the title" | est="0:16.0-0:28.0 (12 s)"]]
Today, how to choose a reporting platform for maintenance data with real prices on the table, five years in view, and the questions a vendor demo never gets round to.

---

## 0B. What you'll get

**MEI:** I'm Mei, an AI-generated presenter for data and reporting.
[[KT kinetic | id=S04 | family=drawn | text="Six stops." | motion="the number punches in, then breaks into its stops as small chips" | sfx=tick | est="0:31.6-0:32.4 (1 s)"]]
Six stops.
[[T14 timeline | id=S05 | family=slide | layout="ledger rows: six stops are lines on a cost ledger with a running total" | text="Six stops" | steps="What you're really choosing; The two contenders; The road to the data; Five years of money; One pack, two builds; Paper still matters" | motion="roadmap as ledger rows: six stops are lines on a cost ledger with a running total" | beats=0.5;1.5;2.5;3.5;4.5;5.5 | est="0:32.4-0:48.0 (16 s)"]]
What you're really choosing between. The two contenders, briefly. The road from Maximo to a report. Five years of money, with the arithmetic shown. One contractor pack built on both platforms. And why paper output still swings this decision.

---

## 1. What you're really choosing

[[CW chapter_wipe | id=S06 | chapter=1 | text="What you're really choosing" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ledger line: a ruled line draws and the chapter number is posted as a ledger entry; chapter bar updates"]]
[[T03 pip | id=S07 | family=photo | pip=Mei | text="The demo always looks good" | kw="meeting room projector chart; presentation audience back" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a meeting room with a projected bar chart on a wall, audience from behind, no faces" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="meeting room projector chart" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="0:48.6-1:06.2 (18 s)"]]
**MEI:** Every vendor demo ends with a beautiful chart filtered by site, and an export to PDF. Both platforms will do that on day one, on a tidy sample of data, in front of an impressed room. That's precisely why the demo tells you nothing.
[[T04 architecture | id=S08 | family=drawn | text="What actually separates them" | motion="five blocks stack as named: where the data lives; who owns the model; how reports reach people; five-year cost; skills you can hire" | beats=1.0;2.0;3.0;4.0;5.0 | est="1:06.2-1:35.8 (30 s)"]]
What separates them is everything around the chart. Which copy of the data does it read, and who keeps that copy healthy? Who designs the model, and who is allowed to change it? How does a report reach a contractor who isn't on your network? What does the whole thing cost in year five, not year one? And when your best report writer resigns, how long does it take to hire the next one?
[[KT kinetic | id=S09 | family=photo | text="Maintenance sits in between." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="Maintenance sits in between." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="1:35.8-1:37.8 (2 s)"]]
Maximo adds one more complication.
[[T03 pip | id=S10 | family=drawn | pip=Mei | text="Caught between two camps" | main="two camps: IBM side with Maximo and Cognos; Microsoft side with Microsoft 365, finance and the board on Power BI; maintenance team in the middle" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="1:37.8-2:00.2 (22 s)"]]
On one side, IBM's own suite, where Cognos is the reporting platform that comes up in every Maximo conversation. On the other, the rest of the company, where finance already builds its board pack in Power BI and everyone has a Microsoft account. Maintenance is in the middle, and both camps expect it to join them.
[[T15 challenger | id=S11 | family=drawn | who=[CHALLENGER] | text="So which one wins?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="2:00.2-2:01.8 (2 s)"]]
**[CHALLENGER]:** So which one wins?
[[KT kinetic | id=S12 | family=photo | text="It depends. Measurably." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="It depends. Measurably." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="2:01.8-2:05.4 (4 s)"]]
**MEI:** That depends on numbers you can collect this month.
[[T03 pip | id=S12b | family=slide | pip=Mei | text="One line decides it" | main="version-1-style slide: one line of arithmetic, capacity quote divided by fourteen equals the break-even number of readers, with a question mark over the reader count" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="2:05.4-2:14.6 (9 s)"]]
And by the end, you'll have a one-line test that tells you at how many readers a capacity licence beats paying per person.

---

## 2. The two contenders

[[CW chapter_wipe | id=S13 | chapter=2 | text="The two contenders" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ledger line: a ruled line draws and the chapter number is posted as a ledger entry; chapter bar updates"]]
[[T02 presenter | id=S14 | family=drawn | slot=[MEI ON SCREEN] | text="Authored, governed, burst" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="2:06.0-2:08.4 (2 s)"]]
**MEI:** Cognos grew up in enterprise reporting.
[[PH photo | id=S15 | family=photo | text="Authored, governed, burst" | photo="Full-bleed: a high-volume printer with paper streaming out, no brand" | kw="industrial printer paper output; printing press sheets" | src="Pexels or Pixabay" | motion="Ken Burns pan along the paper flow" | beats=1.5;3.5 | stock="industrial printer paper output" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="2:08.4-2:41.2 (33 s)"]]
Its strength is the authored report, laid out to the millimetre, sitting on a governed model, and sent on a schedule to many recipients, each getting only their slice. It runs on your own servers, in containers, or as IBM's cloud service. IBM documents that from Maximo Manage nine you can bring your own Cognos Analytics twelve licence. Inside Maximo Application Suite, practitioners report a small number of included authors and a heavy platform footprint, as we saw in the previous episode.
[[T07 comparison | id=S16 | family=slide | text="Power BI's five parts" | motion="five boxes enter as named: Desktop; the service; paginated reports; Report Server; gateway; a licence strip slides under them: Pro, Premium Per User, capacity" | beats=1.0;2.0;3.0;4.0;5.0 | est="2:41.2-3:11.2 (30 s)"]]
Power BI grew up in self-service analysis, and it comes in five parts. Desktop is where models and interactive reports are made. The cloud service is where they're shared and secured. Paginated reports handle fixed-layout documents. Report Server hosts reports on your own premises. And the gateway lets the cloud reach databases behind your firewall. You pay either per person, with Pro or Premium Per User, or for a block of capacity in Microsoft Fabric.
[[T08 metric | id=S17 | family=drawn | text="Power BI list prices from 1 April 2025" | motion="two counters flip: Pro 10 to 14 dollars; Premium Per User 20 to 24 dollars; a 'checked 22 Dec 2026' stamp lands" | beats=1.0;2.5;4.0 | est="3:11.2-3:38.4 (27 s)"]]
Here are the numbers, from Microsoft's own announcement. Since the first of April twenty twenty-five, Pro costs fourteen dollars per user per month, up from ten, and Premium Per User costs twenty-four, up from twenty. Enterprise agreements already signed kept the old price until renewal. And Microsoft's rule is that people with free licences can only open content hosted on F sixty-four or P one capacity, or larger.
[[T15 challenger | id=S18 | family=drawn | who=[CHALLENGER] | text="What about the AI features?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="3:38.4-3:41.2 (3 s)"]]
**[CHALLENGER]:** Doesn't the AI assistant change the picture?
[[KT kinetic | id=S19 | family=photo | text="AI needs a model first." | kw="industrial printer paper output; printing press sheets" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="industrial printer paper output" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="3:41.2-3:43.2 (2 s)"]]
**MEI:** Less than the brochures suggest.
[[T04 architecture | id=S20 | family=drawn | text="Assistants sit on the model" | motion="three layers build bottom up: data, documented model, assistant; the assistant block wobbles when the model layer is removed" | beats=1.0;2.0;3.0;4.0 | est="3:43.2-4:02.8 (20 s)"]]
Both platforms now have assistants that write queries and suggest visuals, and Copilot in Power BI depends on capacity and tenant settings. An assistant pointed at a messy model produces confident nonsense faster. Pointed at a clean, documented model, it saves real time. Either way, the model comes first.
[[T13 checklist | id=S21 | family=slide | text="What the included Cognos covers" | items="Maximo data only; Up to three administrative users build content; Other data sources need full Cognos licences; Price the full licence if you plan to join data" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="4:02.8-4:34.4 (32 s)"]]
One more Cognos detail, from an IBM Community explanation of the entitlement. The Cognos included with the suite is limited to Maximo data, and only up to three administrative users can build dashboards and content. Join finance or telemetry data, and you need full Cognos licences: an administrator, plus explorer or user licences for the people who read. So the included Cognos can't do the job Cognos does best, which is joining Maximo with the rest of the business.
[[T09 chart | id=S22 | family=slide | text="Tracker: The two contenders" | motion="running device: the five-year ledger bar returns; the cost line from this chapter stacks on and the running total updates" | beats=0.5;1.5;2.5 | est="4:34.4-4:40.0 (6 s)"]]
If that's your plan, price the full licence, or the five-year sheet flatters Cognos.

---

## 3. The road to the data

[[CW chapter_wipe | id=S23 | chapter=3 | text="The road to the data" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ledger line: a ruled line draws and the chapter number is posted as a ledger entry; chapter bar updates"]]
[[PH photo | id=S24 | family=photo | text="Not the live schema" | photo="Full-bleed: a server room cold aisle with blue light, empty, no logos" | kw="server room cold aisle blue; data centre aisle" | src="Pexels or Pixabay" | motion="slow dolly forward" | beats=1.5;3.5 | stock="server room cold aisle blue" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="4:40.6-5:00.2 (20 s)"]]
**MEI:** Both tools can connect straight to the production database, whether it's D B two, Oracle or sequel server. That's a trap. A busy dashboard fires dozens of queries per click, and the people who feel it are the planners trying to save work orders at nine on a Monday.
[[T05 migration_path | id=S25 | family=drawn | text="From live system to model" | steps="Live database; Replica or nightly warehouse; Thin reporting views; Star model; Cognos or Power BI" | motion="data token travels left to right; at the views stage, status synonyms collapse into one; at the model stage a star forms" | beats=1.0;2.0;3.0;4.0;5.0 | est="5:00.2-5:29.8 (30 s)"]]
So build a road. A replica, or a warehouse loaded overnight. On top of it, a handful of plain views that the database team owns, so the report builders never touch raw tables. Then a star: one table of work orders, one of status changes, and lookups for asset, location, date and supplier. Resolve status synonyms in the views. Otherwise the one site that invented its own finished status vanishes from every completion figure.
[[T03 pip | id=S26 | family=slide | pip=Mei | text="How the cloud reaches your data" | main="network route card: cloud service, gateway on a server inside the network, replica; a second route for Report Server staying on premises" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="5:29.8-6:04.6 (35 s)"]]
One more piece of the road, specific to Power BI in the cloud. Your replica sits inside your network, so the service reaches it through a gateway installed on a server you look after. That gateway needs an owner, patching and a second machine for resilience, because when it stops, every scheduled refresh fails at once. If your security team won't allow that route, Report Server on premises is the alternative, with a different feature set. Cognos, if it runs inside your network, avoids the question altogether.
[[T15 challenger | id=S27 | family=drawn | who=[CHALLENGER] | text="What about backlog last month? The view only shows today." | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="6:04.6-6:11.0 (6 s)"]]
**[CHALLENGER]:** How do I show the backlog as it stood last month? The views only know today.
[[T12 code | id=S28 | family=slide | text="A nightly snapshot" | motion="insert statement types; a calendar strip fills one cell per night; an 'as of' stamp prints on a report page" | beats=1.0;2.5;4.0 | label="Illustrative, any database" | lang="sql" | est="6:11.0-6:26.2 (15 s)"]]
**MEI:** You can't get yesterday from today's status. Either copy the open work orders into a snapshot table every night, or rebuild history from the status change records. And stamp every page with the time its data was taken.
[[T09 chart | id=S29 | family=slide | text="Tracker: The road to the data" | motion="running device: the five-year ledger bar returns; the cost line from this chapter stacks on and the running total updates" | beats=0.5;1.5;2.5 | est="6:26.2-6:32.6 (6 s)"]]
Half the arguments about which number is right are really about which night it was loaded.

---

## 4. Five years of money

[[CW chapter_wipe | id=S30 | chapter=4 | text="Five years of money" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ledger line: a ruled line draws and the chapter number is posted as a ledger entry; chapter bar updates"]]
[[T02 presenter | id=S31 | family=drawn | slot=[MEI ON SCREEN] | text="List price is the smallest line" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="6:33.2-6:36.4 (3 s)"]]
**MEI:** Licences are only one line of the cost.
[[PH photo | id=S32 | family=photo | text="List price is the smallest line" | photo="Full-bleed: a desk with a calculator, a pen and a printed spreadsheet, numbers unreadable" | kw="calculator spreadsheet desk; budgeting paperwork" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.5;3.5 | stock="calculator spreadsheet desk" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="6:36.4-6:50.0 (14 s)"]]
Put five years on one sheet: people who build reports, people who read them, servers or cloud capacity, the gateway or the network route, training and hiring, and the licences you've already paid for.
[[T09 chart | id=S33 | family=drawn | text="Synthetic estate: forty authors, four hundred viewers" | motion="bars build: all Pro for 440 users over 5 years = 369,600 dollars; viewers alone = 336,000 dollars; a dashed line marks 'capacity quote x 60 months'" | beats=1.0;2.0;3.0;4.0 | illustrative=true | tag="Synthetic example" | est="6:50.0-7:12.8 (23 s)"]]
Take a synthetic estate with forty people building reports and four hundred engineers and supervisors reading them. Put all four hundred and forty on Pro at fourteen dollars, for sixty months, and the list price comes to about three hundred and seventy thousand dollars. The readers alone account for about three hundred and thirty-six thousand of that.
[[KT kinetic | id=S34 | family=drawn | text="Divide the quote by fourteen." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="7:12.8-7:14.8 (2 s)"]]
Which raises the capacity question.
[[T12 code | id=S35 | family=slide | text="The break-even sum" | motion="formula types: capacity price per month divided by 14 = viewers at break-even; an example quote of 5,000 gives about 357 viewers" | beats=1.0;2.5;4.0 | label="Illustrative; use your own quote" | lang="text" | est="7:14.8-7:48.4 (34 s)"]]
There's a one-line test. Divide your monthly capacity quote by fourteen. The answer is the number of readers at which capacity becomes cheaper than per-person licences. If a quote came in at five thousand dollars a month, purely as an illustration, the crossover is about three hundred and fifty-seven readers. Ask for a real quote, because region, term and your agreement all move it. And remember the readers still need somewhere to open reports: capacity changes who pays, not who must be set up.
[[T11 risk_heatmap | id=S36 | family=drawn | text="The two surprises" | motion="two cells turn red as named: 'Power BI is free with Microsoft 365'; 'Cognos is included with Maximo'" | beats=1.0;2.5 | est="7:48.4-8:11.6 (23 s)"]]
Two budget surprises turn up in almost every project. The first: we already have Power BI, it's in our Microsoft licences. Office staff may well have it, but the four hundred engineers usually don't. The second: Cognos comes with Maximo. The included roles may not cover the authors you planned, and someone still has to host the platform.
[[KT kinetic | id=S37 | family=photo | text="People are a cost line." | kw="calculator spreadsheet desk; budgeting paperwork" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="calculator spreadsheet desk" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="8:11.6-8:14.4 (3 s)"]]
And put people on the sheet too.
[[T03 pip | id=S38 | family=drawn | pip=Mei | text="Skills are a cost line" | main="two skill cards: Power BI developers, large hiring pool; Cognos authors, smaller specialist pool; a 'single point of failure' warning on a one-person team" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="8:14.4-8:26.4 (12 s)"]]
Power BI developers are easy to find. Experienced Cognos authors are fewer, though very good. If your reporting would stop when one person leaves, that's a risk with a price.
[[T09 chart | id=S39 | family=slide | text="Tracker: Five years of money" | motion="running device: the five-year ledger bar returns; the cost line from this chapter stacks on and the running total updates" | beats=0.5;1.5;2.5 | est="8:26.4-8:34.4 (8 s)"]]
Write it down as a line in the five-year sheet, with the cost of a contractor to cover the gap.

---

## 5. One pack, two builds

[[CW chapter_wipe | id=S40 | chapter=5 | text="One pack, two builds" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ledger line: a ruled line draws and the chapter number is posted as a ledger entry; chapter bar updates"]]
[[KT kinetic | id=S41 | family=drawn | text="Synthetic example: one contractor pack" | motion="chapter question punches in word by word; accent underline draws" | sfx=tick | est="8:35.0-8:37.8 (3 s)"]]
**MEI:** Now a synthetic requirement, built on both.
[[PH photo | id=S42 | family=photo | text="Synthetic example: one contractor pack" | photo="Full-bleed: a contractor's clipboard and hard hat on a site office desk beside a laptop, no logos" | kw="site office desk hard hat; contractor paperwork" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; 'Synthetic example' tag" | beats=1.5;3.5 | stock="site office desk hard hat" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="8:37.8-9:03.0 (25 s)"]]
Each region gets an interactive view of planned maintenance compliance, reactive response times and backlog, by contractor. And every contractor gets a monthly PDF showing only their own work. Before either build starts, the metric definitions are written down and signed by the people who'll be judged on them: what counts as due, what counts as on time, and which work is excluded.
[[T12 code | id=S43 | family=slide | text="Power BI: say which date you mean" | motion="measure types; USERELATIONSHIP highlights; three date columns on a work order card light one at a time" | beats=1.0;2.5;4.0 | label="Illustrative" | lang="dax" | est="9:03.0-9:33.8 (31 s)"]]
On Power BI, each signed definition becomes a measure. The subtle part is dates. A work order carries a reported date, a target date and a finish date, but the calendar can only follow one of them by default. So each measure names its date explicitly with use relationship. Contractors see only their own rows through row-level security, and their monthly PDF is a paginated report on the same model, sent by subscription with a supplier parameter.
[[T07 comparison | id=S44 | family=slide | text="Cognos: the same definitions" | motion="left: Power BI measure, RLS, paginated subscription; right: Cognos data module calculation, data security, burst by vendor; matching rows link" | beats=1.0;2.5;4.0 | est="9:33.8-9:50.2 (16 s)"]]
On Cognos, the definitions live as calculations in a data module, contractor access is controlled by data security, and the monthly packs are one authored report, burst by supplier. Bursting is something Cognos has done well for a very long time.
[[KT kinetic | id=S45 | family=drawn | text="Check the definition, not the tool." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="9:50.2-9:52.6 (2 s)"]]
And when the two builds disagree?
[[T13 checklist | id=S46 | family=slide | text="Reconcile at the lowest grain" | items="Which date drove the month?; Were cancelled jobs excluded?; Were child tasks counted?; Compare work order by work order" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="9:52.6-10:06.6 (14 s)"]]
Look for the definition first. Did one build put work into months by target date and the other by finish date? Did one leave cancelled jobs in? Did one count child tasks as separate jobs?
[[T09 chart | id=S47 | family=slide | text="Tracker: One pack, two builds" | motion="running device: the five-year ledger bar returns; the cost line from this chapter stacks on and the running total updates" | beats=0.5;1.5;2.5 | est="10:06.6-10:15.0 (8 s)"]]
Then compare the two lists job by job, not percentage against percentage, because two different errors can produce the same headline.

---

## 6. Paper still matters

[[CW chapter_wipe | id=S48 | chapter=6 | text="Paper still matters" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ledger line: a ruled line draws and the chapter number is posted as a ledger entry; chapter bar updates"]]
[[KT kinetic | id=S49 | family=drawn | text="The long tail of documents" | motion="chapter question punches in word by word; accent underline draws" | sfx=tick | est="10:15.6-10:20.4 (5 s)"]]
**MEI:** Maintenance runs on documents: contractor packs, committee papers, insurer returns, audit evidence.
[[PH photo | id=S50 | family=photo | text="The long tail of documents" | photo="Full-bleed: a filing room with archive boxes on high shelves, soft light" | kw="archive room boxes shelves; filing archive" | src="Pexels or Pixabay" | motion="slow tilt up the shelves" | beats=1.5;3.5 | stock="archive room boxes shelves" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="10:20.4-10:24.4 (4 s)"]]
Paper, or at least PDF, quietly decides many platform choices.
[[T09 chart | id=S51 | family=drawn | text="Count your estate" | motion="pie fills: interactive 58 percent; PDF to a distribution list 42 percent; a 'more than a third' marker lights" | beats=1.0;2.5;4.0;6.0;8.0;10.0 | illustrative=true | tag="Synthetic example" | est="10:24.4-11:13.2 (49 s)"]]
On Cognos, a scheduled document sent to a list is central to the product. On Power BI, it's split across two tools, interactive reports and paginated ones, both delivered by subscription, and some subscription options depend on your licence or capacity. So count your current estate. In our synthetic one, forty-two percent of reports were PDFs to a distribution list. When it's more than about a third, weight distribution heavily in the decision. A synthetic airport with several hundred burst packs a month to contractors, committees and insurers kept Cognos for distribution, and allowed Power BI for executive dashboards on the same warehouse, with one dictionary of definitions for both. Two tools can coexist, as long as one number has one definition.
[[T04 architecture | id=S52 | family=drawn | text="Make the decision reversible" | motion="warehouse and metric dictionary blocks build first; Cognos and Power BI blocks snap on top, either can be lifted off without disturbing the base" | beats=1.0;2.0;3.0;4.0 | est="11:13.2-11:30.4 (17 s)"]]
And here's the way out if the scores are close. Build the warehouse and the dictionary of signed definitions first. They outlast any tool. Put either platform on top, and if you change your mind in three years, you rebuild reports, not data.
[[T09 chart | id=S53 | family=slide | text="Tracker: Paper still matters" | motion="running device: the five-year ledger bar returns; the cost line from this chapter stacks on and the running total updates" | beats=0.5;1.5;2.5 | est="11:30.4-11:42.0 (12 s)"]]
Nothing converts reports between the two faithfully, so plan any move as a rebuild, audience by audience, so no meeting ever sees two different numbers for the same thing.

---

## 7. Close

[[CW chapter_wipe | id=S54 | chapter=7 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ledger line: a ruled line draws and the chapter number is posted as a ledger entry; chapter bar updates"]]
[[KT kinetic | id=S55 | family=drawn | text="The decision in four lines." | motion="words punch in; four empty slots draw beneath" | sfx=tick | est="11:42.6-11:45.4 (3 s)"]]
**MEI:** Here is the decision in four lines.
[[T03 pip | id=S56 | family=slide | pip=Mei | text="Recap" | main="version-1-style recap slide: four boxes enter one by one, the highlight moves down as each is spoken" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="11:45.4-12:02.6 (17 s)"]]
Judge the platforms on data, ownership, distribution and five-year cost, not on the demo. Use the twenty twenty-five prices, and divide your capacity quote by fourteen. Put both behind a replica or warehouse with signed definitions. And count your PDFs before you choose.
[[T02 presenter | id=S57 | family=drawn | slot=[MEI ON SCREEN] | text="Article: the cost model, DAX and Cognos examples, decision checklist" | motion="gentle push-in; AI-presenter label in the corner" | beats=1.0;2.5;4.0 | est="12:02.6-12:17.4 (15 s)"]]
The article on the Sky Tecks website has the cost sheet, the measure examples and a decision checklist. Next, the move itself: taking BIRT reports to Power BI, and the security that can disappear on the way.
[[EC end_card | id=S58 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.5 | disclaimer="General information only. Examples are synthetic. Prices are list prices in US dollars as published by Microsoft; confirm current prices and your agreement. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mei is an AI-generated presenter. The voice is synthetic." | next="Migrating BIRT reports to Power BI: the security you lose without noticing" | style="end card in this episode's motif: ledger line" | est="12:17.4-12:24.6 (7 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Prices change: check them on the day you decide.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08: {layers: ["Where the data lives", "Who builds and owns the model", "How reports reach people", "Five-year cost", "Skills you can hire and keep"]}
  S17: {counters: [{label: "Power BI Pro, per user per month", value: "$10 -> $14"}, {label: "Premium Per User, per user per month", value: "$20 -> $24"}], note: "effective 1 Apr 2025 (Microsoft, posted 12 Nov 2024); checked 22 Dec 2026"}
  S20: {layers: ["Data (replica or warehouse)", "Documented model with signed definitions", "Assistant (Cognos assistant or Copilot)"]}
  S25: {stages: ["Live database (DB2 / ORACLE / SQL SERVER)", "Replica or nightly warehouse", "Thin reporting views (status synonyms mapped)", "Star model (WO fact, status change fact, dimensions)", "Cognos or Power BI"]}
  S28:
    code: |
      -- nightly backlog snapshot (illustrative)
      INSERT INTO backlog_snapshot (snapshot_date, wonum, siteid, status, vendor)
      SELECT CURRENT_DATE, wonum, siteid, status_group, vendor
      FROM rpt_workorder WHERE status_group = 'OPEN';
  S33: {bars: [{label: "All Pro: 440 users x $14 x 60 months", value: "$369,600"}, {label: "Viewers only: 400 x $14 x 60", value: "$336,000", colour: red}, {label: "Capacity: your quote x 60", value: "quote"}], note: "list prices; synthetic estate"}
  S35:
    code: |
      break-even viewers = capacity price per month / 14
      illustrative: 5,000 / 14 = about 357 viewers
      (use your own quote: region, term and agreement change it)
  S36: {risks: [{item: "'Power BI is free with Microsoft 365': frontline viewers without Pro need licences or capacity"}, {item: "'Cognos is included with Maximo': included roles may not cover planned authoring; platform hosting is extra"}]}
  S43:
    code: |
      PM On Time % (target month) =
      CALCULATE (
          DIVIDE ( [PM Completed On Time], [PM Due] ),
          USERELATIONSHIP ( WorkOrder[TargetFinishDate], 'Date'[Date] )
      )
  S46: {items: ["Which date drove the month?", "Were cancelled jobs excluded?", "Were child tasks counted?", "Compare work order by work order"]}
  S51: {bars: [{label: "Interactive", value: "58%"}, {label: "PDF to a distribution list", value: "42%", colour: amber}], note: "synthetic estate; threshold: more than a third"}
  S52: {layers: ["Warehouse", "Metric dictionary", "Cognos (removable)", "Power BI (removable)"]}
```

## Pre-gate self-check (tools/build.py, before recording)

| Rule | Need | This file | Result |
|---|---|---|---|
| Runtime incl. wipes and 20 s end card | 12:00-14:30 (cap 15:00) | 12:44.6 | PASS |
| Hook scene first, speech in 5 s | hook_burst first | hook_burst | PASS |
| Title slide in intro | >= 1 | 1 | PASS |
| Roadmap (timeline in chapter 0/0B) | True | True | PASS |
| Numbered chapters | >= 3 | 6 | PASS |
| Photo / B-roll with Ken Burns (+hook) | >= 6 | 6 | PASS |
| Building diagrams (architecture / migration_path, >= 3 events) | >= 4 | 4 | PASS |
| Animated charts or counters (chart, metric, checklist, heatmap) | >= 3 | 12 | PASS |
| Kinetic typography | >= 6 | 10 | PASS |
| Challenger cards | >= 2 | 3 | PASS |
| Presenter / PiP moments | >= 2 | 8 | PASS |
| Distinct layout templates | >= 8 | 17 | PASS |
| Same template twice in a row | 0 | 0 | PASS |
| Illustration scenes with motion (photo/B-roll, hook, drawn diagrams) | >= 6 | 10 | PASS |
| Recap (presenter/pip in Close) | True | True | PASS |
| End card with teaser | True | True | PASS |
| Lower thirds | >= 1 | 1 | PASS |
| Longest gap between visual events (est.) | <= 12 s (target 6) | 10.9 s (S15) | PASS |
| Mean time between visual changes (est.) | <= 6 s | 4.0 s | PASS |
| Kinetic scenes <= 6 words and <= 6 s | 0 over | 0 | PASS |
| YAML payload parses | True | True | PASS |
| Addendum: photo/B-roll scenes (family photo) | >= 8 | 11 | PASS |
| Addendum: version-1-style animated slides (family slide) | >= 6 | 16 | PASS |
| Addendum: never more than 2 scenes in a row from one family | 0 runs of 3 | 0 | PASS |

The engine gate (tools/gate_v3.py) can only run on shots.json after narration is recorded and rendered; this table predicts it from the cues.
