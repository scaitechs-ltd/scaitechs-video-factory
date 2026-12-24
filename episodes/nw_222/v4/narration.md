# Hazards, Precautions and Lockout in Maximo: Put Safety Information on the Work Order: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; UK = "U K"; HSE = "H S E"; OSHA = "oh sha"; IT = "I T". Read at about 150 words a minute.

Spoken words: 1526. Estimated runtime at 150 wpm: 10:10 plus a 20 s end card.

## Part 1 (159 words, about 1.1 min)
### Hook

**NARRATION:** Eighty-five per cent of the dangerous machines had their lockout steps in Maximo. The safety team was pleased.

Then somebody opened the work orders for those machines. Almost one in three went to the machine without those steps.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

And today that sentence matters more than usual. This is a film about software. It is not safety advice. Competent people in your organisation decide on risk assessments, isolations and permits, under the rules of your country. A field in Maximo never proves that a machine is safe. A competent person proves it, at the machine. Nothing in Maximo, and no printed work order, replaces a permit or an isolation certificate.

What Maximo can do is carry the information to the person who needs it. The numbers you just heard are invented. We'll use them to find out where that information gets lost.

## Part 2 (184 words, about 1.2 min)
### The file nobody has

**ADA:** Picture an excellent risk assessment. It's correct, it's signed, and it's on a shared drive. Now picture the work order. It says, "Replace pump seal".

Between those two, there's only somebody's memory.

Maximo can hold safety information as records, linked to the asset, the location or the job plan. When the work order is created, the information can arrive with it.

There are four kinds. A hazard says what can hurt you, like stored pressure. A precaution says what reduces the risk. A hazardous material says what substance is there. And a tag out says how to isolate one machine or one location. Inside it are the lock out operations: each valve or switch, the position it needs, and the order of the steps.

A safety plan groups these for a type of work. Think of it as a sister to the job plan. The job plan asks, how do we do this? The safety plan asks, how do we all go home?

This is for Maximo seven point six and for Manage in Maximo Application Suite nine. Confirm the details on your release.

## Part 3 (130 words, about 0.9 min)
### Something a person can check

**ADA:** Before we talk about links, look at the words. A lot of safety libraries say things like "take care".

Take care of what? How? Nobody can tick that.

"Electricity" is a school subject. "Four hundred volt supply at panel P seven" is a hazard. "Isolate the pump" is a wish. "Switch Q three to off, lock and tag" is something a colleague can check. And "take care" becomes "prove dead before you touch". These are invented examples. In your plant, a competent person writes the real text.

And keep it short. If every work order arrives with twenty-five general hazards, people scroll. And the one that matters scrolls past with the rest. General rules belong in training. The work order is for what's special about this machine, and this job.

## Part 4 (244 words, about 1.6 min)
### Eighty-five, then seventy

**ADA:** Now the sums from the beginning, all invented. A plant has two hundred assets. The safety team says that eighty of them need an isolation before maintenance.

First question. Do those eighty have a tag out in Maximo? Sixty-eight do. That's eighty-five per cent, and on a slide it looks good. Twelve don't.

Second question. Did the steps reach the work? In one month, there were three hundred work orders on those critical machines. Two hundred and ten carried the steps. That's seventy per cent.

So ninety work orders went out without them. But look closer, because they aren't all the same.

Thirty-six were on a machine with no tag out at all. The record doesn't exist. That goes to the competent person, who writes the isolation.

The other fifty-four were on a machine that did have one. Somebody had done the hard part. The steps were in the library, and the link to the work order was missing. That goes to the planner and the Maximo administrator.

The bigger group didn't need one new word of safety text. It needed a connection.

**CHALLENGER:** So when the steps are missing, does the technician just carry on and use experience?

**ADA:** No. If the isolation is missing or unclear, the work doesn't start. The competent person decides what's needed, under your own safe system of work.

And please hear the other half too. A missing record isn't permission to work, and a complete record isn't permission either.

## Part 5 (200 words, about 1.3 min)
### Finding the gaps

**ADA:** To find your own gaps, you need something that Maximo may not have: a clear mark on the machines that need an isolation. In the article it's a custom field. The list behind it comes from the safety team. Never from the IT team.

With that mark, one query finds the critical assets with no tag out. A second finds open work on those assets where the work order shows none. They only read data. Confirm the table names on your release, because an industry add-on may keep isolations somewhere else. And if your team attaches the tag out to the location, not the machine, include the location. Otherwise you'll report gaps that aren't there.

Put the second query on the planner's home page. Each row means: stop, and ask the competent person.

And when the list is empty? That isn't an approval. It shows that a record exists. It doesn't show that the record is right.

One more trap. Work orders keep their own copy of the safety records. If you improve the safety plan today, don't assume that last week's work order has noticed. Test that on your release, and tell the planners which open work to refresh.

## Part 6 (260 words, about 1.7 min)
### When the lock comes off

**ADA:** We tend to think about the moment the lock goes on. Accidents also happen when it comes off. A guard is still open. There's a tool inside. A colleague is still in there.

So the record should follow the whole job. This is a picture of the record, not an isolation procedure. For that, you follow your own.

The planner checks that the isolation is on the work order. At the machine, somebody compares it with reality. Competent people isolate, and prove it. The work is done. Then the machine is checked, everyone is clear, and an authorised person removes the isolation.

Your own procedure says who may remove a lock, and who may restore the energy. Maximo can record that decision. It cannot make it.

And then a last step, the one that keeps the library alive. If something was different, correct the record. Give technicians one easy way to report it, such as a follow-up work order for the safety lead.

Because machines change. In an example from the article, a small project gave a machine a second electrical supply. The project closed. The tag out still named one switch. A technician tested before touching, found the second supply, and stopped.

That was a good technician, and a bad record. Now every modification has a task for the safety records, and the project can't close until a competent person has checked the tag out at the machine.

The rule underneath is short. If the machine and the record disagree, the work stops, and the competent person is told.

## Part 7 (160 words, about 1.1 min)
### What the official texts say

**ADA:** Read the official guidance for your own country, together with your safety lead.

In Great Britain, the Health and Safety Executive publishes H S G two five three, on safe isolation of plant and equipment. The second edition is from two thousand and six. In the United States, there's OSHA standard nineteen ten point one four seven, the control of hazardous energy. People simply call it lockout tagout. It asks for a periodic inspection of the procedures, at least once a year, by an authorised employee who isn't using the procedure being inspected.

Wherever you are, "who reviewed this in the last year?" is a good question for your safety lead.

**CHALLENGER:** We have Maximo. Doesn't that give us a permit system?

**ADA:** Not on its own. Standard Maximo holds safety information. A full permit to work system has approvals, handovers and suspensions, and that's a different thing. IBM and others sell products for it. And even there, a competent person decides.

## Part 8 (189 words, about 1.3 min)
### Tomorrow morning

**ADA:** Tomorrow morning, ask your safety lead one question. Which ten machines worry you most?

Open the last work order for each one, exactly as the technician sees it. On paper, or on the device they carry. Count how many show the isolation. That number will tell you more than a project plan.

Then take one machine, and one hour, with a competent person. Walk around it first. Is every energy source on the list, including stored energy? Does each label on the machine match the label in the record? Does the order of the steps work in practice? And who will review it next, on what date?

There's a free Excel sheet with the article for that comparison. It compares records only. It can't show you an energy source that nobody wrote down. That's why the walk comes first.

### Close

**ADA:** The queries, the review sheet and the links to the official guidance are on the SCAITECHS website.

**NARRATION:** Thanks for watching. The examples were invented, and the sources were checked in December 2026. This film is about records. At the machine, follow your own procedure and your competent person, every time.
