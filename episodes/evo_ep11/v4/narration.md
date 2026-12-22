# Moving Data Into MRI Evolution: Load Order Is the Migration

Spoken script. Presenter: Ada (AI-generated presenter). Challenger lines are read by a second voice, placeholder name "Challenger" (voices not chosen). Words are word for word the narration in scenecues.md; spoken forms (Sky Tecks, CAF-M, D B two) are as the voice should read them. Timings at 150 words a minute.


## Part 1 (492 words, about 3:16, starts 0:00)


### Cold open

**ADA:** Six months after go-live, an auditor points at one asset and asks: where did this record come from?

**ADA:** One team answers in ten seconds. Another spends two days digging through old spreadsheets and emails.

**ADA:** I'm Ada, an AI-generated presenter.

**ADA:** The difference isn't the tool. It's the method. Filling an import template is the easy part. Today: a source-neutral method for moving data into MRI Evolution, so that every record can explain itself.


### The route

**ADA:** Eight steps, in six chapters. Decide what to leave behind. Understand the target. Profile and map, with versions. Load in dependency order. Four ways it usually goes wrong. And reconcile, rehearse, and cut over.


### What to move, and what to leave

**ADA:** Step one is deciding what not to move. Every source has years of records that would only clutter the new system. So agree three buckets with the business: what must load by go-live, what can load in the first ninety days, and what stays behind in a read-only archive. Closed sites, disposed assets, and the old job history usually belong in that last bucket. The signatures matter. Six weeks in, someone will ask why last year's jobs aren't in the new system, and the signed scope is the answer.

**ADA:** Leaving history behind doesn't mean losing it. A read-only archive, searchable by site and asset, answers the occasional what happened here in two thousand and nineteen, without loading ten years of closed jobs into a live system. Agree how long the archive is kept, and who can search it, with whoever owns your records policy.

**ADA:** And write every exclusion as a rule, not a choice.

**ADA:** A rule can be re-run on the next extract and gives the same answer every time. Exclude assets disposed before a cut-off date, unless they're statutory. Exclude sites closed before contract start. If the same rule runs in every rehearsal, the counts become predictable, and surprises become visible.


### Know the target before you map

**ADA:** MRI's current government framework listing describes its route plainly: the client extracts and cleanses the data, loads it into MRI's import templates, and MRI uploads and validates it. So the templates are the contract between you and MRI. Get them early, for your configured system, not a generic set. Ask which fields MRI validates on upload, what a rejection report looks like, and how long a full upload takes, because those three answers shape your rehearsal plan.

**ADA:** Then build a target data dictionary for the configured system: each entity, its mandatory fields, the controlled lists it uses, and what it depends on. Confirm it with whoever configured Evolution, because a mandatory field you didn't know about is a rejected row in every rehearsal. And make sure the test environment you rehearse into is configured like production will be. A rehearsal against last month's configuration proves very little.

**ADA:** Here's one that bites. If your classifications and task templates arrive through an SFG20 interface, don't load them again through the migration templates. Two sources for one list means duplicates, and duplicate classes mean duplicate planned maintenance.


## Part 2 (872 words, about 5:48, starts 3:16)


### Profile, then map with versions

**ADA:** Step three: measure the source before deciding anything. In a synthetic source of eighteen thousand four hundred asset rows, two thousand one hundred and fifty had no asset type, six hundred and forty had site names that matched nothing, about a thousand looked like duplicates, and there were thirteen hundred and eighty distinct descriptions.

**ADA:** Those numbers come from a handful of queries on a staging copy: counts of blanks per column, values that don't match a reference list, and distinct values with their frequency. An afternoon's work that sizes the next three months.

**ADA:** Run it on a copy in staging, never on the live source, and keep the results. When the second extract arrives a month later, run the same queries again. If the blanks have doubled, someone in the business needs to know before you load anything.

**ADA:** Step four: the mapping specification. Every rule in plain English, with an identifier, an approver, and the version it arrived in. Descriptions containing emergency light map to the emergency lighting class, approved by the electrical lead, version one point one. Floor labels G F and ground map to floor double zero.

**ADA:** Assets with status scrapped are excluded. Each rule is short enough to read aloud, and specific enough to run as code. With thirteen hundred and eighty distinct descriptions, don't write a rule for each. Map the most frequent ones in workshops with the trade leads, use keyword rules for the middle, and send the rare leftovers to a site check instead of guessing. The next episode shows how far that gets you. Keep every mapping decision in the specification, even the ones that seem obvious today, because in a year nobody will remember why boiler house became plant room.

**ADA:** Version the rules, not just the data.

**ADA:** When a rule changes between rehearsals, the version number changes, and every row records which version shaped it. That's half of the ten-second answer from the opening.

**ADA:** Step five: decide where each problem gets fixed. In the source, if it's still being used every day. In staging, for one-off transformations like floor labels. Or after go-live, when only a site visit can settle it, with an owner and a date.

**ADA:** What you must never do is fix the same problem twice.

**ADA:** The classic trap is correcting records by hand in the test system after rehearsal one. They look fixed. Then rehearsal two reloads from source, and every hand fix disappears. Every correction has to become a rule, or a change in the source.


### Load in dependency order

**ADA:** Step six is the one that gives this episode its title. Entities depend on each other, so they load in order. Reference lists first: statuses, priorities, floor codes, location types. Then sites, buildings and floors. Then locations. Then classifications and instruction sets. Then assets, which need all of those. Then schedules, which need assets and instruction sets. And last, any open work.

**ADA:** Load out of order, and rows are rejected.

**ADA:** And the reasons have nothing to do with their quality: a perfect asset row fails because its room hasn't been loaded yet.

**ADA:** Load each stage as a numbered batch, check its counts, and only then start the next stage. A failure in stage three is a two-hour fix. Discovered after stage seven, it's a full reload. Time each stage in rehearsal, so the cut-over plan uses measured durations, not hopes.

**ADA:** And stamp provenance on every row. Four fields: the source system, the key the record had there, the mapping version, and the load batch. Store them in user-defined fields or a cross-reference table that you keep. That's the other half of the ten-second answer.

**ADA:** Follow one synthetic asset. In the old system it was row A S T four four one seven, described as emerg light, ground floor. Rule M fourteen made it emergency lighting. Rule M twenty-two set its floor to double zero. It loaded in batch three of rehearsal two. Six months later, when the auditor asks, one lookup shows all of that.

**CHALLENGER:** Four extra fields on every row? Isn't that overkill?

**ADA:** It costs a few columns in staging. The first time a client disputes an asset count, or an auditor asks why a schedule exists, it pays for itself many times over.


### Four ways it goes wrong

**ADA:** Four failures turn up again and again, and industry write-ups on failed implementations list most of them. First, cleansing takes longer than planned. Teams plan two weeks and need six, because the business has to make decisions, not just the data team. Which of two conflicting addresses is right? Is this unit still on the contract? Only someone who owns the answer can say.

**ADA:** Data work is fast. Business decisions are slow.

**ADA:** Second, reference lists loaded after the records that need them, so whole batches fail. Third, a mapping specification kept in someone's head or in a file nobody versions, so rehearsal two doesn't behave like rehearsal one. And fourth, no owner for the fixes deferred to after go-live, so the after-go-live list quietly becomes permanent.

**ADA:** Every deferred fix gets a name and a date.

**ADA:** The cure for the first is to start the decision workshops in week one, before anyone has loaded anything, and to put a business owner, not a data analyst, in charge of each list.


## Part 3 (564 words, about 3:45, starts 9:05)


### Reconcile, rehearse, cut over

**ADA:** Step seven: reconcile in three layers. Layer one is counts. Every extracted row is either excluded by a rule, loaded, or rejected with a reason. Here: three thousand and fifty excluded, fifteen thousand two hundred and ten loaded, a hundred and forty rejected. Eighteen thousand four hundred. Every row accounted for.

**ADA:** Layer two is values: key fields compared row by row between staging and Evolution, like class, location and status. Counts can match while values don't. Layer three is a sample: fifty records opened on screen, and five sites checked on foot. Put all three layers in one reconciliation report per rehearsal, and compare rehearsals side by side, so a change in any number has to be explained.

**CHALLENGER:** And the hundred and forty rejects? Do we just fix them by hand?

**ADA:** Group them by reason first. Sixty-two missing a mandatory field, forty-one pointing at unknown locations, twenty-five with invalid classes, twelve duplicate keys. Most can be fixed by a rule, which survives the next rehearsal. In our synthetic project, rule fixes took rehearsal two down to eleven rejects, each one a genuine question for a site visit rather than a data error.

**ADA:** Step eight: rehearse at least twice, the second time against a fresh extract and at full volume, then write the cut-over hour by hour, with a named owner on every line, and a deadline after which you fall back rather than keep fixing. On Monday morning, each site or contract owner confirms their own statutory assets are there. And keep the source system read-only for a few weeks afterwards, so any question about a record can still be checked against where it came from.

**ADA:** Between the last rehearsal and the real weekend, the source keeps moving. Engineers still add assets, close sites and correct serial numbers. So compare the final extract with rehearsal two's, by source key. In our synthetic project: ninety-six new keys, thirty-one keys gone, and two hundred and fourteen rows where at least one mapped field had changed.

**ADA:** That's three lists a person can review in a morning. New rows run through the same rules. Gone rows need a reason: disposed, merged, or deleted by mistake. Changed rows are checked for anything that moves a record between buckets, like a status that now excludes it.

**ADA:** Then freeze the source for the final forty-eight hours.

**ADA:** Anything urgent in those two days goes on a short paper form, and is keyed in after go-live with its own batch number, so even those records can explain where they came from.

**ADA:** The same eight steps work from spreadsheets, from another CAF-M system, or from an E A M system. Only the extraction changes. If your source is IBM Maximo, the separate Maximo to Evolution series covers that extraction in detail; the load order, the provenance and the reconciliation are exactly the same.


### Close

**ADA:** So: decide what to leave behind, by rule. Get the real templates and a target dictionary. Profile first, and version the mapping rules. Load in dependency order, with provenance on every row. And reconcile counts, values and a sample, twice, before the real weekend.

**ADA:** Next time, the method under pressure: three hundred sites, forty-one thousand rows, and twelve weeks to go-live.

**ADA:** MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is professional advice.

**ADA:** Thanks for watching.


---
Total: 1928 words, about 12:51 at 150 wpm, plus about 0:10 of end-card music and holds (cap 15:00).
