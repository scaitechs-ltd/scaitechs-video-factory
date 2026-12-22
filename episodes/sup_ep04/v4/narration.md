# Worked Example: Escalating a Data Corruption Issue in IBM Maximo 7.6.1.x - narration

Presenter: Ada (AI-generated presenter). Challenger lines use the placeholder voice 'Challenger' (no voice chosen).
Words: 1819. Estimated runtime at 150 wpm incl. 20 s end card: 12:32.
Written forms are shown (captions); the SSML step speaks them (DB2 as 'D B two', SCAITECHS as 'Sky Tecks', CAFM as 'CAF-M').


## Part 1  (349 words, about 2.3 min)

### 0. Hook
**Ada:** Five assets in the wrong building. A planner offers to fix them by hand.
**Ada:** The real number was six hundred and twelve.

### 0B. Roadmap
**Ada:** I'm Ada, an AI-generated presenter. This is a synthetic worked example of the smallest kind of ticket turning into a serious data incident, and how each support level handled it.
**Ada:** Level one routes it. Level two measures it. The service owner contains it. Level three finds the cause and the exact extent. Then the correction, and a load redesigned so it fails safely.

### 1. Level one: route, don't fix
**Ada:** Our synthetic setting is a heritage trust that looks after a hundred and forty historic properties, on IBM Maximo seven point six point one with SQL SERVER.
**Ada:** Every night at two, a load brings in asset updates from a separate condition survey system: condition scores, attributes, and sometimes a new location, when a surveyor finds an asset somewhere the register doesn't expect.
**Ada:** Location matters here more than anywhere. Preventive maintenance creates work against each asset's current location, and engineers drive to wherever the register says. At a heritage property that can be an hour down a country lane.
**Ada:** At ten past nine, a planner logs a P4: five assets showing in the wrong property. There's a workaround, and they'll happily fix them by hand.
**Ada:** Level one opens each record's history. All five were changed by the same overnight load, under the integration user.
**Ada:** That's the question that matters: who, or what, made the change?
**Ada:** The knowledge base has a clear rule: location changes made by an automated process go to level two. So level one routes it, with the asset numbers, the change time, the process name, and a link to the rule it followed.
**Challenger:** It's only five records. Wouldn't fixing them by hand have been quicker?
**Ada:** Quicker today. But the ticket would have closed as resolved, and the load would have run again that night. When a person makes a wrong change, five is five. When a process does, five is a sample. And a hand fix destroys evidence too: the history then shows two changes, and the pattern gets harder to see.


## Part 2  (271 words, about 1.8 min)

### 2. Level two: scale and priority
**Ada:** Level two confirms the change came from the integration user, then filters the asset list in the application: assets that user changed in last night's load window. It compares their locations with the last asset export. About six hundred had moved, across thirty-eight properties. No database access needed.
**Ada:** Then level two looks downstream. Preventive maintenance had already generated next week's work orders against the wrong properties.
**Ada:** So the priority goes up to P2, with the reason on the ticket: a systematic location change by the nightly load, about six hundred assets, future work orders affected, and the load runs again tonight.
**Ada:** Changing a priority isn't a triage failure. Changing it silently is.

### 3. Contain before you fix
**Ada:** Should level two have stopped the load straight away? Pausing an interface has its own cost, so the service owner decides, on level two's recommendation. Three questions settle it. Will the load run again before a fix is ready? Is the damage growing with each run? Does anything urgent depend on tonight's data? Yes, yes and no. So the load was paused at quarter past twelve, and the decision log got one line: time, decision, decider, reason, and when it will be reviewed.
**Ada:** If a load can run in a safe mode, say condition scores only with no location changes, prefer that to a full pause, and agree how the backlog will be replayed in order.
**Challenger:** Who actually has the authority to pause an interface?
**Ada:** The service owner, every time. Support recommends, the owner decides, and the decision log records why. That pause is what kept this to two working days. Every extra night would have added more.


## Part 3  (173 words, about 1.2 min)

### 4. Level three: the partial match
**Ada:** Level three finds the root cause. The survey system had changed its property reference format, dropping a leading zero. A synthetic code like B07 became B7.
**Ada:** The load matched property references with a partial match. B7 now matched B70, a different property whose code contains the same characters, and the first match won. Records that matched nothing were skipped without a word.
**Ada:** The robust version accepts only an exact match on a normalised code, within the right site.
**Ada:** Normalise both sides, and B7 and B07 are the same property. A change normalisation can't absorb produces no match at all, and the record goes to an exception file for someone to review.
**Challenger:** Why would anyone write a partial match in the first place?
**Ada:** Usually for convenience, because the codes didn't quite line up on day one. It works perfectly, until the source changes its format.
**Ada:** And testing didn't catch it, because the test data still used the old codes.
**Ada:** The missing zero didn't cause this. It exposed a load that guessed instead of stopping.


## Part 4  (269 words, about 1.8 min)

### 5. Measuring the exact extent
**Ada:** Measuring the extent exactly is what turns a correction from guesswork into a controlled change. Level three used two independent sources.
**Ada:** First, audit records. The trust had switched on Maximo's electronic audit for the asset location, so each change was written to an audit table with the user and the time. Bruno Portaluri's Maximo blog has a clear walk-through of setting this up.
**Ada:** Second, the previous night's backup, restored to a non-production copy, which shows every asset's location before the load. Join the two, read-only, and you get the exact list: asset, old location, new location, and time of change. A second read-only query finds the planned work orders that inherited a wrong location. Both run on the copy, and both are cross-checked against the planners' own list. Don't rely on the asset move history alone: whether a direct location update writes it depends on how the change was made and on your release. Audit records are the safer independent source.
**Ada:** The backup matters because audit only shows what changed. The restored copy shows what was true before, independently.
**Ada:** The load updated nineteen hundred and forty assets that night, and six hundred and twelve had their location changed. Twenty-one properties lost assets, seventeen wrongly gained them, and a hundred and forty-seven future work orders pointed at the wrong place. None had started.
**Ada:** Thirty-eight properties in all. And here's the step people skip.
**Ada:** Before reversing anything, level three asked the survey team whether any moves were real.
**Ada:** None were. If some had been, they would have been left exactly where they were. Putting a real move back is corruption too.


## Part 5  (284 words, about 1.9 min)

### 6. Correct, reconcile, communicate
**Ada:** Now the fix, in order. The load was already paused. The correction was built from the audit trail and the backup, tested on a copy, and checked against the extent list. The affected rows were exported, the change was approved and applied, and the hundred and forty-seven work orders were cancelled with a recorded reason and regenerated against the right properties. Cancelling with a reason, rather than quietly editing, keeps the trail honest: anyone looking later can see what happened and why.
**Challenger:** So they just ran an update statement on the database?
**Ada:** No. For a few hundred assets, the safer default is the application route: re-send the correct locations through a supported mechanism, such as an inbound integration or MxLoader, the tool by Bruno Portaluri. The application applies its business rules and keeps related data and history consistent. The database was used only to build the list and to prove the result.
**Ada:** Then asset counts per property were reconciled against the backup, and all hundred and forty matched.
**Ada:** Communication ran alongside. Planners got four sentences the same afternoon: which properties were affected, don't issue next week's planned work for them until it's regenerated, reactive work is unaffected, and confirmation follows by six tomorrow. From first report to corrected data took two working days. Day one: routing, scale, containment and cause. Day two: extent, correction and reconciliation. And no maintenance was done in the wrong place.
**Ada:** Everything went into one correction package on the change record: the description and the six-hundred-and-twelve-row list, the survey team's confirmation, the method and the load file, test evidence from the copy, the export taken before the change, the approvals, and the reconciliation, with twenty assets spot-checked in the application.


## Part 6  (473 words, about 3.2 min)

### 7. Loads that fail safely
**Ada:** The five whys put the root cause in the process, not the data. The partial match was never reviewed after Go-Live. The load had no volume threshold and no exception route. And nobody had agreed with the survey system's owner to announce format changes. That's now a written agreement: format changes are announced, with sample files, before they go live.
**Ada:** A load that meets something unexpected should stop or set it aside, not guess. Exact matching on a normalised key, scoped by site. Unmatched records to an exception file that someone reviews. The load changes only the fields it owns, with audit on each of them. And every interface gets its own integration user, so history shows exactly which process made a change.
**Ada:** One rule would have made this a non-event.
**Ada:** More than twenty location changes in one run? Stop and alert. On a normal night this load moved fewer than ten.
**Ada:** The load would have stopped at two in the morning, and someone would have looked at it over coffee. Level three's five-line root cause note went into the knowledge base: symptom, cause, extent, fix, and recommendations with owners. The next analyst who sees an odd location change will find it in seconds.
**Ada:** Three months later, the survey system changed format again. This time it was announced, tested, and absorbed with no incident at all.
**Ada:** The pattern turns up everywhere. A telematics feed that quietly switches from miles to metres and fires usage-based maintenance early. An HR sync that loses the employee number, matches on name and date of birth, and merges people, which makes it a personal data incident as well. Every one of them starts as a small, odd-looking ticket.

### 8. Close
**Ada:** So: five wrong records is a symptom. Ask who or what made the change, and route it if it wasn't a person. Re-prioritise as the impact becomes clear, and write the reason down. Pause what's still causing damage. Measure the extent from audit and a backup, read-only, and confirm real changes with the data owner. Correct through the application, reconcile, then redesign the load so it stops and asks.
**Ada:** On Maximo seven point six point one, it matters even more. IBM's base support ended in September twenty twenty-five, and the paid extension year ended in September twenty twenty-six. Sustained support brings no new fixes, so your own team is the last line. The same pattern applies on Maximo Application Suite and MRI Evolution, and on SQL SERVER, ORACLE or DB2. One thing to try this week: list every automated load that can change a location, and check that each one has a threshold and an exception file.
**Ada:** Next: a six-week hypercare plan, week by week.
**Ada:** Thanks for watching. Ada and her voice are AI-generated, and every example is synthetic. SCAITECHS is independent and not affiliated with IBM or MRI Software.

