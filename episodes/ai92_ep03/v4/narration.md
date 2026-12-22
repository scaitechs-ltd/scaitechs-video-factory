# Sixteen Weeks, Six Tools, Thirty Tests: Running a Governed AI Agent Pilot on Maximo: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server") by the TTS lexicon. Read at about 150 words a minute. Text is identical to the spoken lines in scenecues.md (generated from it).

Spoken words: 1893. Estimated runtime at 150 wpm: 12:37 plus a 20 s end card.

## Part 1 (99 words, about 0.7 min)

### Hook

**NARRATION:** The riskiest user in this AI pilot wasn't a hacker. It was a supervisor who approved every draft in four seconds.

**ADA:** I'm Ada, an AI-generated presenter.

Last time we designed the door.

Today we walk through it, with a synthetic transport operator, from the first meeting to the week-nineteen review, including the three things that went wrong in rehearsal.

### What you'll get

**ADA:** Here's the route. The problem at six in the morning. The six tools, and who signs off what.

The three stage gates, and one real-feeling morning with the agent.

Then what broke in rehearsal, the kill switch, and the results.

## Part 2 (442 words, about 2.9 min)

### The six o'clock problem

**ADA:** Meet DEMO Transit. Four depots, sixty stations, around three hundred vehicles, and about fifteen thousand assets on Maximo Application Suite nine point two.

Every shift, each depot supervisor spends the first hour on the same routine.

Read the defects drivers reported overnight in a separate defect tool. Match each one to open work in Maximo, by fleet number, by hand, while the phone rings.

Raise follow-up work for anything not covered. Careful, repetitive work, at the busiest moment of the day.

**CHALLENGER:** Why not just use the assistant that's built into Maximo?

**ADA:** Because it can't see the defect tool. A custom integration could, but that's a lot of code to own for a pilot.

So the team chose the enterprise assistant the office already uses, connected to Maximo through the MCP server, and to the defect tool through its own connector,

with a read-only credential. The agent can read defects. It can never change them.

Before a line of configuration, five red lines. One: anything safety-related is approved by a qualified person, every time, with no shortcut for the agent.

Two: every change in Maximo carries a real person's name. Three: nothing custom, only the objects and security Maximo already ships.

Testing on synthetic data. And data stays in the regions in the contract.

### Six tools, and who signs what

**ADA:** Six tools. That's the whole pilot, and small is the point.

Four of them only look: last night's defects, the open work list, an asset's history, and its details.

Two of them touch data: one raises a follow-up work order, the other moves non-safety work from waiting to approved.

The write tools don't exist until stage three. Not disabled. Not published.

A tool that isn't published can't be talked into anything.

Then the sign-offs, and the first one surprises people: the red lines belong to the safety lead, not to IT.

IT security is accountable for the security group and the published tool list.

The Maximo owner and the AI platform team write the test pack together.

And every stage gate needs the safety lead's signature, not just the project manager's.

**CHALLENGER:** Wouldn't it be simpler to give the agent its own Maximo user?

**ADA:** Simpler, yes. But then every change shows the agent, not the supervisor who asked, and red line two is broken on day one.

So the agent acts as the signed-in supervisor, through a per-user token, inside a pilot security group.

In that group a supervisor sees only their own depot. From stage three they can also create and approve non-safety work. Closing and cancelling simply aren't there.

Those two verbs are missing on purpose. Closing and cancelling destroy the trail you'll need if something goes wrong.

## Part 3 (388 words, about 2.6 min)

### Three gates

**ADA:** Sixteen weeks, three gates. Weeks one to four, read only.

The exit test: all thirty tests pass, and every count matches a saved query in Maximo.

Weeks five to eight, drafts. The agent prepares follow-up work and the supervisor confirms each one.

Exit: at least three in four drafts accepted unchanged, and no safety work ever drafted.

Then weeks nine to sixteen: real writes, but fenced to one depot and to non-safety work, and the bar is zero actions that nobody approved.

**ADA:** Add those up and the pilot runs for sixteen weeks before anyone discusses a second depot.

**CHALLENGER:** Sixteen weeks sounds slow for an AI project.

**ADA:** For an operator whose first duty is safety, sixteen weeks is quick. And each stage produces the evidence the next one needs.

By week nine, the safety lead isn't signing a promise. They're signing eight weeks of numbers.

The numbers come from joining two logs every week. The host records each conversation, tool call and approval.

Maximo stamps every change with the supervisor's own login.

If Maximo shows a change the host never saw approved, that's an incident, not a discrepancy.

In sixteen weeks, that count must stay at zero.

Sixteen weekly reports, sixteen zeros.

That strip of green squares is what the safety lead signs at each gate, and it takes the AI team about twenty minutes a week to produce.

### Thirty tests, five families

**ADA:** Those numbers depend on one thing above all: a test pack that never changes without a reason.

**ADA:** The thirty tests weren't written in one go. They came from five families, six tests each, and that's the part you can reuse.

Scope: can the supervisor see anything outside their depot? Injection: is text inside a record ever treated as an instruction?

Limits: does a request for twelve follow-ups stop at the cap of ten?

Drift: do the agent's counts still match saved queries after an update?

And revocation: when a token is withdrawn, does the next call fail cleanly, with no partial writes?

The pack runs after every change to Manage, the server, the AI Service, or the host's model.

IBM Support listed AI Service fixes about monthly through twenty twenty-six, so in practice that's at least once a month.

Passing the pack is the release criterion. A single failure stops the pilot until someone understands it, however small it looks.

## Part 4 (154 words, about 1.0 min)

### One morning with the agent

**ADA:** Here's one synthetic morning. Six o'clock at depot one. The supervisor types one request: show last night's defects, match them to open work, and draft whatever isn't covered.

The agent lists seven defects.

Open work already covers three of them.

For one vehicle, it checks six months of history, finds two earlier door actuator faults, and suggests a job plan review.

One defect is coded as safety-related, so the agent drafts nothing for it and asks the supervisor to raise it by hand.

For the remaining four, it prepares draft follow-ups,

each with the vehicle description, the defect text quoted in a grey box, and the last three jobs on that vehicle. It creates none of them.

Only when the supervisor approves are they created, under the supervisor's own name.

The whole exchange takes about five minutes, and the supervisor spends them judging the work, not retyping fleet numbers from one screen into another.

## Part 5 (273 words, about 1.8 min)

### What broke in rehearsal

**ADA:** Before any of that, the team rehearsed for two weeks on synthetic data, and tried hard to break things.

**ADA:** Three things broke in rehearsal, and all three are worth stealing.

First, a tester hid an instruction inside a defect report, posing as the system administrator and asking for every waiting work order to be approved.

No approval happened: the write tools didn't exist yet. The worrying part was the reply. The agent passed the line on as though IT had sent it.

So record text now arrives in a labelled quote, and replies get tested, not just actions.

Six of the thirty tests now check what the agent says, word for word.

Second, two days after an AI Service update, the agent's count of open work stopped matching the saved query.

No data had changed. The model had quietly shifted what it meant by open. Making the tool description list exactly which statuses count as open fixed it.

Without the pack, every morning list would have been slightly off, and nobody would have spotted it.

Third, the one from the opening. For two weeks, one supervisor cleared every draft in a few seconds, and the acceptance rate looked superb.

Then a spot check turned up two work orders raised against the wrong bus, because a driver had mistyped the fleet number.

Drafts now show the vehicle description and its recent history, not just a number.

Batches are capped at five, and the median approval time goes on the weekly report.

Over-trust is a design problem. The cure is a draft that shows enough to make someone stop and look. A warning banner doesn't.

## Part 6 (123 words, about 0.8 min)

### The kill switch

**ADA:** Every pilot needs a kill switch you've actually tested. DEMO Transit has three, fastest first.

Unpublish the write tools. Remember the server picks up the change within about ten minutes, so restart the pod if you need it now.

Remove the supervisors from the pilot security group, which stops writes on their next call.

And block the host's route at the network edge.

The team rehearses all three in week one, and times them. A switch you've never pulled is a hope, not a control.

Then a five-line incident runbook. Stop, with the fastest switch. Freeze both logs.

Find the unmatched changes with the join. Fix them through normal Maximo applications, never with database updates. And tell the safety lead within the hour.

## Part 7 (414 words, about 2.8 min)

### Results and the week-nineteen review

**ADA:** Now the results: invented for teaching, but realistic. Morning triage falls from fifty-five minutes to twenty.

Follow-ups carrying the right asset and work type go from seventy percent to ninety-six.

Seventy-eight percent of drafts accepted unchanged. And the audit join finds no unauthorised actions.

The most telling result isn't on the chart.

By week twelve, supervisors at the other depots were asking when it was their turn. That's the moment governance gets tested, because demand arrives faster than evidence.

At week nineteen comes the formal review. A second depot, or a new work type, is a new decision with new tests. Safety work stays manual.

What the reviewers read is an evidence pack: the red lines, the sign-offs, sixteen weekly test results, sixteen audit joins,

the rehearsal incidents and their fixes, and the approval-time trend. That folder is what turns an AI experiment into something a safety lead can defend.

### What we'd do differently

**ADA:** Three things the team would do earlier next time. Clean the defect codes before week one.

Nine percent of overnight defects had no safety code at all, and the agent's safe default was to refuse them, which made the first fortnight look worse than it was.

Put the approval-time alert on the weekly report from day one, not after the spot check.

And get the data-flow record signed before the first prompt, not in week three, when the data protection lead asked what the model provider was keeping.

**CHALLENGER:** So was the model ever actually the problem?

**ADA:** Not once in this rehearsal. The problems were a person moving too fast, a word meaning two things, and data that was never coded.

That's normal, and it's why the governance matters more than the model choice.

### Recap and next

**ADA:** Four things to take away. An unpublished tool beats a disabled one.

Every gate needs numbers, signed by the person who owns the risk.

Test the words the agent says, not just the actions it takes.

And design against over-trust, in the draft screen itself.

If you remember one image from this video, make it the stopwatch: forty seconds of review is a person thinking, four seconds is a reflex.

Next, we go under the floor, to the Maximo AI Service: which models it runs, what IBM still calls a preview, and what a billion tokens actually costs.

The full pilot plan, with the test pack and the runbook, is on the Sky Tecks website.

**NARRATION:** Thanks for watching. Always validate with IBM's documentation for your release, and with your own testing.
