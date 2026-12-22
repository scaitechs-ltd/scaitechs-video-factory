# A Power BI Technician Dashboard for MRI Evolution

Spoken script. Presenter: Mei (AI-generated presenter). Challenger lines are read by a second voice, placeholder name "Challenger" (voices not chosen). Words are word for word the narration in scenecues.md; spoken forms (Sky Tecks, CAF-M, D B two) are as the voice should read them. Timings at 150 words a minute.


## Part 1 (500 words, about 3:20, starts 0:00)


### Cold open

**MEI:** Half past seven, in a plant room corridor. An engineer looks at the phone and asks: what on my list is already late?

**MEI:** The app is excellent at the job in front of them. Across all twelve open jobs, it has no answer.

**MEI:** I'm Mei, an AI-generated presenter.

**MEI:** Data and reporting is my usual beat, so Ada has lent me her series for one episode. We're going to build a small Power BI report that answers an engineer's questions in seconds, on a phone, and never writes a single value back into MRI Evolution.


### The route

**MEI:** Here's how the build runs. First, see what the product already offers. Then seven questions, each with a written definition. A data route that's actually permitted. A star-shaped model. Measures proved with a pencil. Security proved with two logins. A layout made for a phone. And what changed after a month's pilot.


### Built-in first

**MEI:** Start inside the product. Version seven adds Agora Insights, MRI's dashboards for facilities, assets and the wider portfolio, along with the Agora Assistant. And MRI's own reporting offer is built on S S R S plus its dashboard tool. If any of that answers your engineers within the licence you already pay for, stop here, and save yourself a project. Give it a fair test: put the seven questions you'll hear in a moment to the built-in tools first, and note which ones they answer.

**MEI:** Going outside needs a reason you'd be happy to read out in a meeting. Perhaps Power BI already carries your management reporting. Perhaps you must blend in data Evolution doesn't hold, like overtime or vehicle tracking. Or perhaps a measure has to match an existing report to the decimal place. Record the reason, and test it again at every upgrade, because the product may catch up.

**MEI:** One rule doesn't bend: read-only.

**MEI:** Engineers still accept, update and finish their jobs in the app. This report sits next to it on the home screen. It never replaces it, and nothing typed into it changes a job.


### Seven questions

**MEI:** The synthetic team behind this build: thirty-eight engineers, five supervisors. Two forty-minute workshops, one with each group, and a strict rule: version one answers seven questions, and nothing more.

**MEI:** From the engineers: what's on my list today, what's already late, which statutory tasks are coming up, how am I doing, and which kit keeps breaking. From supervisors: who has too much, and which jobs are about to miss their target.

**MEI:** Each question then gets a written meaning, before the first visual is drawn. Late means still open after its target date. Fixed first time means no second visit and no return of the same fault on the same asset inside a fortnight. Keeps breaking means three or more reactive jobs on one asset within ninety days. About to miss means its next target falls within two hours. Every line is copied from the management reporting definitions, so a number on a phone never contradicts a number in a board pack.

**MEI:** No written meaning, no visual.


## Part 2 (709 words, about 4:43, starts 3:20)


### The data route

**MEI:** Next, where the data comes from. You need jobs, assets, locations and engineers, a few times a day. With a hosted service, connecting Power BI straight to the production database is normally off the table, and rightly so. So the route is agreed in writing with MRI and your I T team: a scheduled extract, a reporting copy, or an interface, whichever your contract offers. It lands in a staging area with a named owner, and an alert when a load fails.

**MEI:** Staging is also where codes become names, and where every timestamp gets converted, once.

**MEI:** Watch out for the route nobody owns: one analyst exporting a grid every morning by hand. It's reliable right up to their first week off.

**MEI:** Then check the refresh sums against your licence. Microsoft's limit is eight scheduled refreshes a day on shared capacity, and forty-eight on Premium, Premium Per User or Fabric capacity. A refresh every two hours from seven till five is six a day, inside the smaller limit with two in reserve. Every hour from seven till six is twelve, which only the larger capacity allows.

**CHALLENGER:** Data that's up to two hours old, though. Is that good enough?

**MEI:** To plan a day's work, yes. To handle an emergency, no. So the top of every page shows the time of the last refresh, and one sentence: for live job status, use the app. If a supervisor genuinely needs minute-by-minute status, that's a job for the product's own live views, not for a refreshed report.


### A star model

**MEI:** Now the model. Put one jobs table at the centre, one row per job; our synthetic year has about ninety-three thousand of them. Around it go four lookup tables: sites, assets, engineers and dates. Each one filters jobs, and the filter only ever flows one way.

**MEI:** Two-way filters are tempting, and they cause the hardest problems you'll meet: security rules that leak in surprising ways, and pages that slow down for no obvious reason. Two small additions earn their place. A one-row table written at every refresh, so each page can say how old its data is. And a proper date table, with weeks that start on Monday, matching how supervisors plan.

**MEI:** Before writing a single measure, make a test set you can check on paper: eleven invented jobs, frozen at midday on a Wednesday. Two engineers. A lift with history. A pump whose fault came back. An urgent job about to run out of time. Tiny, but full of the cases that break measures.

**MEI:** Small test sets find big mistakes, and you keep them forever.


### Measures, checked by hand

**MEI:** The first measure counts late jobs: open, with a target date before today. It deliberately ignores the page's date filter, because a late job is late whichever week you happen to be looking at.

**MEI:** Response compliance needs more care. Count only jobs whose target time has already passed. Otherwise every morning a crop of early arrivals, not yet due, inflates the figure, and it sinks back by the afternoon. The breach watch measure works the other way round: open jobs whose next target falls in the coming two hours, sorted soonest first.

**MEI:** Then the step most builds skip: compare the report with a pencil. Engineer one has four open jobs: one late, one due today. Four targets have passed, three were met, so seventy-five per cent. Five reactive jobs are finished, but the pump's fault returned within a week and the lift needed a second visit, so three of five were fixed first time: sixty per cent. One asset keeps breaking: the lift. If any figure in the report disagrees with the pencil, the report is wrong until proved otherwise.

**CHALLENGER:** We're in the UK. Do time zones even matter?

**MEI:** More than you'd expect. The Power BI service evaluates today and now in U T C. During British Summer Time, someone opening the report at twenty-five to one in the morning is still in yesterday, as far as the measures are concerned. Our synthetic year showed it: the management report said ninety point three per cent, the first version of the dashboard ninety point two. The gap was forty-two jobs with targets in the last hour of summer evenings.

**MEI:** Convert every timestamp once, in staging. Compare UK times with a UK clock, never the service's own, and test both clock-change weekends.


## Part 3 (724 words, about 4:49, starts 8:03)


### Security, tested as two people

**MEI:** Who sees what is the job of row-level security. The usual dynamic design reads the identity of whoever is signed in, keeps only their row in the engineers table, and the relationship passes that restriction on to their jobs. Supervisors get a second rule that filters on the supervisor column, so they see their whole team.

**MEI:** Prove it with two logins before anyone else gets access. Power BI Desktop's view as role lets you become engineer seven: one open job. Then become their supervisor: five open jobs across the team.

**MEI:** Now the line that catches experienced teams. These rules only restrict people who are viewers. A synthetic team gave all forty-three users workspace membership to save time, and every engineer could read every colleague's figures. Share it as an app, give users viewer access, and keep the workspace for the handful who build and maintain it.

**MEI:** Next, engineers asked to compare themselves with the team. But a team average built from secured rows is just their own figure again. The answer was a tiny summary table of team results, secured by team: the average is visible to everyone, and no individual's numbers are.

**MEI:** Keep the people mapping in one place: the engineers table holds each person's sign-in name and supervisor, maintained from the same source as the job data. When someone joins or moves team, the next refresh fixes their access, and nobody edits security by hand.


### The phone layout and the pilot

**MEI:** Then the phone. Microsoft's guidance for mobile layouts is short: the most important visuals go first, only cards, K P Is and buttons may sit side by side, and nothing smaller than nine-point text. Design each phone page alongside its desktop page from the start. On the today page, jobs sort by priority and then by target time, and every row carries the site, the room and the asset. One small touch the pilot loved: tapping the address opens the phone's maps app.

**MEI:** Designed for the phone, not squeezed onto it.

**MEI:** Then speed. Engineers open this standing in a corridor on a mobile signal, so set a budget: the today page ready in under five seconds. Power BI Desktop's performance analyser times every visual on a page. In our build the jobs table alone took four seconds, because it sorted all ninety-three thousand rows before narrowing them to one engineer's open work.

**MEI:** The fix was an is-open flag, worked out once in staging.

**MEI:** With a page filter on it, the table was ready in under one second. Fewer visuals help too, because each visual runs its own query. So the phone pages keep only what the seven questions need.

**MEI:** And treat every change as a release. Publish to a test workspace first, rerun the pencil test set and the two-login check, time the phone page, then update the app. It takes twenty minutes, and it's the difference between a report people trust and one they quietly stop opening.

**MEI:** Engineers get four pages: today, statutory work, my performance, and assets that keep failing. Supervisors get two more: team workload, and jobs close to breach. In the pilot, supervisors checked breach watch at ten and at two, and moved work between engineers before targets were missed, not after.

**MEI:** The pilot ran for four weeks with one supervisor and eight engineers. Seven of them opened the today page every single morning. The performance page made people nervous, so team averages were added and the purpose was agreed in writing: coaching, never discipline. Eight weeks after the whole team had it, the share of status changes tapped in real time had gone from sixty-eight per cent to eighty-three.

**MEI:** When people can see their own list, they keep it up to date.


### Close

**MEI:** To sum up. Look inside the product first, and keep a written reason for building outside it. Seven questions, one page of meanings. A permitted, owned, read-only data route, refreshed within your capacity. Measures checked against a pencil, at midnight too. Security proved with two logins, and everyone else a viewer.

**MEI:** Ada's back next time, with client portals in MRI Evolution Reach, and a phone call at ten past four on a Thursday afternoon.

**MEI:** MRI Evolution is a product of MRI Software, and Power BI is a Microsoft product. Sky Tecks is independent and not affiliated with either. Examples are synthetic, and nothing here is professional advice.

**MEI:** Thanks for watching.


---
Total: 1933 words, about 12:53 at 150 wpm, plus about 0:10 of end-card music and holds (cap 15:00).
