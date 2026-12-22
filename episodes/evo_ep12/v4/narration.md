# Case Study: 300 Sites Into MRI Evolution in Twelve Weeks

Spoken script. Presenter: Ada (AI-generated presenter). Challenger lines are read by a second voice, placeholder name "Challenger" (voices not chosen). Words are word for word the narration in scenecues.md; spoken forms (Sky Tecks, CAF-M, D B two) are as the voice should read them. Timings at 150 words a minute.


## Part 1 (574 words, about 3:49, starts 0:00)


### Cold open

**ADA:** Three hundred and twelve sites. Forty-one thousand spreadsheet rows. Two thousand seven hundred ways of describing equipment. And twelve weeks until the contract starts.

**ADA:** On day one, planned maintenance has to be running.

**ADA:** I'm Ada, an AI-generated presenter.

**ADA:** A synthetic facilities provider has just won a maintenance contract from a synthetic retailer: stores, two distribution centres and a head office. Evolution is already live and configured, so the platform isn't the problem. The data is. Last time we set out the method in eight steps. This time it has a deadline.


### The route

**ADA:** Twelve weeks, in five stages. What arrives, and what's in scope. The site list first. The head and the tail of the descriptions. Surveys, in three tiers. Two rehearsals, and a test against the contract. Then go-live, and the first ninety days.


### What arrives

**ADA:** Week one. What lands on the project desk is a site list with three hundred and twelve rows, eleven asset spreadsheets split by trade and region, about forty-one thousand rows in all, and PDF certificates covering roughly sixty per cent of the sites.

**ADA:** The columns differ from sheet to sheet. A few carry serial numbers, a few carry install dates, and most carry neither. One kind of air conditioning unit turns up as A C unit in one sheet, A slash C in another, and split unit cassette two in a third.

**CHALLENGER:** Isn't that just a badly prepared handover from the last provider?

**ADA:** Partly. But every inherited register looks like this, because a dozen people kept it over a decade, each for their own reasons. The team treats the pile as raw material to be refined, not as a register to be copied.

**ADA:** The PDFs are useful evidence. They prove a fire alarm was serviced at a store last October. But they can't be loaded as rows, so they're indexed by site and type, and used later to check the register, not to build it.

**ADA:** So weeks one and two set the scope, signed by both sides. By day one: every live site, the maintainable asset register, and the statutory and contractual schedules. The rest of the asset list and old certificates follow within ninety days. And some things never load: stores that have closed, kit that's been removed, and the old provider's job history, which goes to a read-only archive.


### The site list first

**ADA:** Profiling every sheet shows the size of the job. Thirty-nine hundred rows name a site in a way the site list doesn't recognise. Seventy-two hundred say nothing useful about what the asset is. Around forty-six hundred are probably the same kit twice. Eleven hundred and fifty belong to stores that have shut. And eighty-five sites have a postcode that can't be right.

**ADA:** Where to begin? With the sites, because every other row hangs from one.

**ADA:** If a row can't be tied to a site, it can't be loaded, it can't get a schedule, and nobody can be sent to it. Seven duplicate rows and five closed stores come out, leaving exactly three hundred. Each gets one agreed name and one site code, and addresses are checked against the postcode pattern, with test records on reserved Z Z postcodes so they can never be mistaken for real ones.

**ADA:** The thirty-nine hundred mismatched names aren't fixed one by one. A lookup table of about a hundred and forty spellings, each pointing to a site code, resolves them all, and it's reused in every rehearsal.

**ADA:** Fix the lookup once, and every row follows.


## Part 2 (762 words, about 5:04, starts 3:49)


### Head and tail

**ADA:** The biggest single task is turning free-text descriptions into controlled asset types. The forty-one thousand rows use about twenty-seven hundred different descriptions. Sort them by how often they appear, though, and the three hundred most common account for roughly eighty-five rows in every hundred.

**ADA:** So the team works in four moves. Count every description. Map the top three hundred in workshops with the engineering leads, one trade at a time. Apply keyword rules to the next band, so anything containing split, cassette or V R F becomes an air conditioning type, with a sample checked by a person. And send the long tail to the surveys instead of guessing.

**ADA:** Each decision becomes a written rule with a name against it. Descriptions containing E L, emerg light or emergency lighting map to the emergency lighting type.

**ADA:** Guessing two thousand rare descriptions wastes weeks and still gets them wrong.

**ADA:** The workshops are short and focused: ninety minutes per trade, with the engineering lead, the top descriptions on screen, and the controlled type list beside them. Six workshops map the head. The keyword rules take the middle band to about ninety-four per cent of rows. The rest go to the surveyors.


### Survey where it matters

**ADA:** Three hundred sites can't all be surveyed in four weeks, so the surveys run in three tiers. Tier one, at every site, covers the kit with legal or safety duties: fire, water, gas, electrical distribution, lifts, and refrigeration wherever food is sold. At a sample of thirty sites: everything, chosen to cover every region and every store format. And at the rest: verification on the first planned visit, using the mobile asset tools.

**ADA:** The statutory tier is non-negotiable. Day-one compliance matters more than day-one completeness.

**ADA:** Size the surveys before you promise them. The statutory tier takes about two and a half hours a site, including travel, so three hundred sites is seven hundred and fifty hours. At seven and a half productive hours a day, that's a hundred surveyor-days. The thirty full surveys take about a day each: thirty more. A hundred and thirty surveyor-days, in a four-week window of twenty working days.

**ADA:** So seven surveyors, not the five in the first plan, with ten days in reserve.

**ADA:** That reserve covers refused access and stores that can't spare an hour. Book the surveyors in week three, because survey firms fill up. And give each one a block of barcode labels and a fixed route by region, so nobody drives past a store that someone else is visiting tomorrow.

**ADA:** The thirty-site sample produces two numbers that matter. Roughly one listed non-critical asset in eight has gone: twelve per cent. And of everything the surveyors actually found, about eight per cent appeared on no spreadsheet.

**ADA:** Put those together. For every hundred listed rows, about eighty-eight assets really exist. And if those eighty-eight are ninety-two per cent of what's actually on site, the true count is about ninety-six. So the register is roughly the right size, but one asset in eight is the wrong one.

**ADA:** Right size, wrong assets.

**CHALLENGER:** Do we really tell the client the inherited register is that far off?

**ADA:** Yes, in week five, in writing, with the plan to close the gap. If the client hears it after go-live, from an engineer standing in front of a unit that isn't on the list, it sounds like your mistake.


### Two rehearsals

**ADA:** From week eight, the whole load is run twice into a test copy of Evolution, and each run ends with a reconciliation report. In the first, the site load is clean: three hundred and twelve in, twelve set aside by rule, three hundred through, nothing bounced. Assets: forty-one thousand extracted, ninety-eight hundred excluded by agreed rules, thirty thousand nine hundred and fifty loaded, two hundred and fifty rejected.

**ADA:** Check it: nine thousand eight hundred, plus thirty thousand nine hundred and fifty, plus two hundred and fifty, is forty-one thousand. Every row accounted for.

**ADA:** The planned schedules aren't copied from the old sheets; they're built from the loaded assets and the task library, and forty-eight thousand two hundred of them go in, with a hundred and forty bounced. Each bounce gets a reason, not just a tally. Most of rehearsal one's came from rooms missing from the hierarchy and mandatory fields nobody had mapped. After rule fixes, rehearsal two rejects just twenty-eight asset rows, each a genuine question for a site visit.

**ADA:** Rehearsal two also proved the timings, which matter as much as the counts. The full load took eleven hours, so the cut-over plan gives it a whole Saturday, with Sunday morning for reconciliation and fixes.


## Part 3 (594 words, about 3:57, starts 8:54)


### Test the workload, not just the data

**ADA:** Loaded data can be correct and still produce the wrong workload. So each rehearsal ends by producing the contract's first month of planned work, and laying it next to the service schedule in the contract, line by line. Two problems surface.

**ADA:** One: the contract lists sixty-four food stores needing refrigeration checks, but only fifty-two get them. The fridges are in the register. The schedules, though, were linked through a store-format code, and twelve stores had been coded differently. One extra mapping rule fixes all twelve, and keeps them fixed in every later run.

**ADA:** Two: every quarterly schedule begins on contract day one, so a whole quarter's quarterly visits would fall in the first week, followed by silence. The fix is to spread start dates across the quarter by region and trade, the same stagger method as the university case.

**ADA:** Week twelve: the final load runs over a weekend against a written cut-over plan, in the rehearsed order, with counts checked after every stage and a fall-back deadline. The go call is made on Sunday afternoon, from the final reconciliation, not from anyone's mood.

**ADA:** On Monday, every regional manager checks their own sites.

**ADA:** Two questions per site: are the statutory assets there, and does the first week's planned work look right? Engineers receive their first jobs on their phones the same morning, and the helpdesk keeps a short log of anything that looks wrong, so the first week's surprises feed straight into the exception report.


### The first ninety days

**ADA:** The register's real life begins at go-live; the project isn't over. For ninety days, three things run side by side. On each first visit, engineers confirm what's there, adding missing kit and retiring what's gone. Every week, an exception list shows assets without schedules, schedules on retired assets, and any site with no statutory kit recorded, and each line carries a name and a week.

**ADA:** No exception without an owner.

**ADA:** And historical certificates are attached site by site, named to one convention: certificate type, store number, month and year. By day ninety, every statutory certificate from the last twelve months is attached to its site and asset, and an auditor can find any of them in seconds.

**ADA:** On day one, all three hundred sites have their statutory assets verified, and thirty, the survey sample, are fully verified. By day ninety, two hundred and ten sites are fully verified, and open register exceptions have fallen from nineteen hundred to two hundred and sixty.

**ADA:** What carries over from this invented project to a real one? Six things. Clean the site list first. Map the head and survey the tail. Statutory before complete. Rehearse twice. Test the workload against the contract. And tell the client early how accurate the inherited data really is.


### Close

**ADA:** So: scope signed in week two, and the site list fixed before anything else. Three hundred descriptions mapped in workshops, the tail left to surveys. Survey statutory kit everywhere and a sample everywhere else, and share what the sample says. Reconcile every row, twice. And generate the first month of work before you trust any of it.

**ADA:** That's the end of this series, and of the register's journey from first spreadsheet to verified estate. Next, the Support and Hypercare series begins: what good level one to level three support looks like after go-live, starting with a finance report eighteen per cent below the platform's own figures, and no error on any screen.

**ADA:** MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software.

**ADA:** Examples are synthetic, and nothing here is professional advice. Thanks for watching.


---
Total: 1930 words, about 12:52 at 150 wpm, plus about 0:10 of end-card music and holds (cap 15:00).
