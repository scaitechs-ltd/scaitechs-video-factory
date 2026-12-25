# User Acceptance Testing With Real Work, Not a Click List: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M"; EAM = "E A M"; UK = "U K"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1451. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (112 words, about 0.7 min)
### Hook

**NARRATION:** Open the job screen. Press New. Choose a building. Press Save. Did it save? Yes, or no?

A tester can say yes to forty lines like that, and still not know whether the system helps on a wet Monday morning.

**ADA:** I'm Ada, an AI-generated presenter.

A click list tests the click list. Today, you'll learn how to test the work instead. How to choose the testers, what to say while they work, which is almost nothing, and how to find the role that never tested at all.

The team and the figures are invented. This is general information, not legal advice. The sources on personal data and monitoring are for the UK.

## Part 2 (242 words, about 1.6 min)
### A situation, not instructions

**ADA:** User acceptance testing asks one question. Can these people do their work with this change? It isn't a hunt for programming faults. The project team does that first, with its own tests.

So give the tester a situation. Don't say, "Press New, then Save." Say, "Somebody reports a leak, and gives you the old room number."

Don't say, "Open the planner." Say, "Two technicians are ill. Move their week."

If the tester can't find the button, that's a result. A click list would have hidden it.

### Who should test?

**ADA:** Managers often test for their teams, because they're easier to book. But a manager sees the reports, not the night shift.

So choose testers by role, and by situation. The night operator is alone, there's no manager, and the on-call list is wrong. The technician has no signal, wears gloves, and is missing a part. Only they know what that's like.

Invite one person who dislikes the change, because they know what can go wrong. Invite one who joined recently, because they still notice what the others have learned to ignore.

If somebody in the team uses a screen reader, large text, or only the keyboard, include that person and that equipment. A change can work for everybody else, and still lock one colleague out.

And ask for a fixed time. Eight testers, with two sessions of ninety minutes each, is twenty-four hours of work. Agree that with their managers before you agree the release date.

## Part 3 (288 words, about 1.9 min)
### Four things first

**ADA:** Testers give you their patience once. If nobody can sign in during the first hour, the second session will be half empty.

So four things must be true before you invite them. The project team has run its own tests, and repaired the serious faults. Every tester has signed in, with the rights of the real role. The data looks like real work. And outgoing emails, texts and interfaces go nowhere, or to a test address.

Be careful with that data. A copy of the live system holds names, phone numbers, and notes about tenants or staff. Invented records are the safest choice. Masked ones are better than real ones, but a job note or a rare address can still point to a person.

So before you use a real or a masked copy, ask the person responsible for data protection. Agree who can open it, and when it's deleted.

And agree in writing what "accepted" means, before the first session. If you set the limit after the results, every result will do.

### Watch, and say very little

**ADA:** In a session, two testers sit together. One works, the other comments, and then they change places. Somebody from the project sits behind them and writes. That person doesn't touch the mouse, and doesn't explain. It's harder than it sounds.

When a tester asks, "Where do I click now?", answer with a question. "Where would you look?" Then write down the first place.

If four people look in the same wrong place, they aren't wrong. The button is in the wrong place.

For each finding, write the task, what the person expected, what happened, the record number, and whether the work could continue. A screenshot helps, if it shows no real names or phone numbers.

## Part 4 (267 words, about 1.8 min)
### It's not an exam

**ADA:** You test the system, not the people. So tell the testers before the session who will watch, what you'll write down, who reads it, and how long you keep it.

Write the role in your notes, not the name. If only one person has that role, the role is as good as a name, so ask them first. Never use the notes to judge anybody's work.

And don't record the screen, the voice or the face without advice from the person responsible for data protection.

### Forty-six findings

**ADA:** After the first sessions, our invented team had forty-six findings. The project manager went a little pale. Then they sorted them into four piles.

Fourteen were faults. The system didn't do what was agreed. Repair them, and test again.

Nine were gaps. The system did exactly what was agreed, but the agreement was wrong, so the work couldn't be done. The business owner decides those: now, later, or a workaround.

Fifteen were about learning. It worked, but people didn't find it.

And eight were new ideas. Nice ones, for a later release.

Only the first two piles can stop the release. That's twenty-three findings, not forty-six.

**CHALLENGER:** So for the learning pile, we just send everybody to a training course?

**ADA:** Careful. "They need training" is the easiest way to close a finding. If more than half of the testers miss the same thing, change the screen, not the people.

Do the sorting with three people. One from the project, one from the business, and one who saw the sessions. Take one hour, and stop there. What's still open goes to the business owner.

## Part 5 (269 words, about 1.8 min)
### Silence is not acceptance

**ADA:** It's day ten. Somebody says, "No more complaints. So it's accepted."

Is it? Perhaps the night shift never tested.

So keep a plan, with one line for each pair of role and task. Keep the results in a second list. Then one query, or a filter in a spreadsheet, shows every pair that isn't accepted in its latest run. And it shows every pair that nobody tried.

Our example had eight planned pairs. Four came back as open.

One was a leak in a renumbered room, for the night help desk. "Nobody tried it." The day help desk had accepted that same task. If you look only at a list of tasks, it's done. Look at the pair of role and task, and there's the hole.

Another one was a trap. A technician accepted a task. In the next run, a second technician refused it. The latest run counts, so the line stays open.

**CHALLENGER:** Then why not run it a third time?

**ADA:** Because you'd be waiting for the answer that you want. If two people disagree, talk to both of them.

### One night, one cost centre

**ADA:** Here's what silence can cost. In an invented case, a new job form was accepted by email, in one afternoon. On the first night, the only operator couldn't save a call.

The form demanded a cost centre. The day team knows those codes by heart. The night operator had never seen one, and nobody had asked the night shift.

Now the field is optional for urgent calls, and the planner fills it in the next morning. And "night help desk" is a fixed line in every test plan.

## Part 6 (134 words, about 0.9 min)
### A decision with a name

**ADA:** At the end, there are three possible decisions. Accept, because no daily task is blocked and every pair was tried. Accept with conditions, with a named list of open findings, each with a workaround, an owner and a date. Or don't accept, because the work would stop, or an important role hasn't tested.

Who signs? The person who lives with the result, like the head of the help desk. The supplier can't accept its own work. And the project manager shouldn't do it alone.

One sentence is enough. It names the version, the people, the date, and the open findings. If the version changes after the signature, test the changed part again.

And afterwards, thank your testers. They're the ones their colleagues will ask first. But ask them before you name anyone in public.

## Part 7 (139 words, about 0.9 min)
### Tomorrow morning

**ADA:** Tomorrow morning, take the last change that your team accepted. Write down the roles that use it. Then ask, for each role, who tried it, and with which task.

If one line stays empty, you know which colleague to visit. Bring one situation with you, and no instructions.

Then turn one line of your next click list into a real situation. Just one. See what happens.

### Close

**ADA:** The best sound in a test session is somebody saying, "Hm, that's strange." Write it down, and keep your hands off the mouse.

The query, the four piles, and the list for your first day are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The findings were invented, and we didn't run the query on a CAFM or EAM product. Try it on your own release, with your own night shift.
