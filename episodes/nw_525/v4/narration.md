# Which Maximo Workflows Belong Inside Maximo, and Which Do Not?: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; API = "A P I"; SQL = "sequel"; DB2 = "D B two"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1448. Estimated runtime at 150 wpm: 9:39 plus a 20 s end card.

## Part 1 (82 words, about 0.5 min)

### Hook

**NARRATION:** One manager wants to move every Maximo workflow to the cloud. Another wants to keep them all.

They're both asking the wrong question.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The team, the steps and the hours are invented.

You'll learn how to judge each step of a workflow, which steps should stay in Maximo, and how to count the hours honestly. We'll also meet a team that should change nothing at all.

## Part 2 (142 words, about 0.9 min)

### Cut it into steps

**ADA:** Many workflows grew for years. They approve things. But they also send reminders, copy values, wait for other systems, and hold a record while somebody reads a document.

So "Should this workflow move?" has no good answer. One workflow mixes different kinds of work. Cut it into steps, and judge each step.

There are three possible answers. Keep the step inside if it decides something, controls a status, protects people or creates evidence. Think about another place if it only reads, sorts, informs or connects systems. And if it does nothing useful, remove it.

### Start with the bin

**ADA:** Begin with the steps you can remove. A removed step needs no new platform, no contract and no support.

But be careful. A step that looks useless can be a control that somebody asked for. So ask the process owner first, and the auditor if you have one.

## Part 3 (199 words, about 1.3 min)

### What stays, and why

**ADA:** Four kinds of step stay in Maximo.

Approvals come first. The person who approves needs the current record, the limit and the history. If the decision happens in another tool, two systems must agree about one fact. One day they won't. Then you need a rule for which one is right.

Next, status changes. A status can start planning, purchasing and cost posting. So leave the change to Maximo and its security groups. And remember, a workflow alone doesn't stop somebody from changing a status by hand. If people don't need that right, take it away.

Then safety. If a permit or an isolation goes wrong, people can get hurt. A competent person decides, not an outside service.

And finally, evidence. An auditor asks who approved, when, and with which right. That answer is easier to defend when it sits beside the record.

**CHALLENGER:** But our approvals are slow. People never open the Maximo inbox. Wouldn't a modern tool fix that?

**ADA:** Often it wouldn't. Look for the cause first. Perhaps the role has only one person in it, or there's no time limit. Then a new tool gives you the same delay in a new place. Measure before you move.

## Part 4 (171 words, about 1.1 min)

### What can leave

**ADA:** So what can go? Reading a quotation or a certificate is a good candidate. So is sorting a free-text request, finding possible duplicates, or checking a supplier in another system.

For each one, ask what comes back into Maximo. It should be small. A suggested value, a list to check, or a result with a date.

There's one firm exception. Urgent and safety calls need their own route to a person, before any outside step. They must never wait for a service to sort them.

### Leaving the workflow isn't leaving Maximo

**ADA:** Some steps should leave the workflow, but stay in Maximo. A reminder after three days belongs in an escalation, which is a scheduled check with an action. Copying a field on the same record belongs in a small script.

And notifications? Teams often move them first, because they look harmless. Ask what happens if the message doesn't arrive. If the answer is "nothing", it can go outside, or it can stop. If work depends on it, it's part of the process, and somebody must monitor it.

## Part 5 (315 words, about 2.1 min)

### Six questions

**ADA:** For the steps that are left, ask six questions. The first three protect you, and one yes keeps the step inside.

Does it approve, reject or change a status? Can a wrong answer hurt people, or break a legal or contract duty? Will an auditor ask for it as evidence?

If all three answers are no, go on. Does the step need information that Maximo doesn't hold? Can people do the work by hand if the service is down for a day? And can you check the result cheaply before anyone uses it?

Three times yes, and you have a good candidate for another place.

**CHALLENGER:** And if the work can't continue by hand?

**ADA:** Then fix that first. The same is true if you can't check the result. And if Maximo already holds everything the step needs, you probably don't need a cloud service. A script or an escalation may be enough.

### A border that can't move

**ADA:** Now draw the border. The outside service gets a copy of a few fields. It returns a suggestion. A person decides in the workflow, and Maximo changes the status.

Keep the suggestion in separate fields, so it never replaces the real value before somebody accepts it.

**CHALLENGER:** If the service is good, why not let it approve the easy ones?

**ADA:** Because then you've moved the decision, not the preparation. And it's technically possible, so you have to block it. IBM's guide shows how a program can complete a workflow assignment.

So give the outside part its own user, with few rights. It has no right to approve, or to change a status. It belongs to no role and no person group that receives assignments. And it never uses a person's account or key. Results come back through the API or the integration framework, never by SQL into Maximo's tables.

And set a time limit. If no answer comes, the record goes on to a person.

## Part 6 (242 words, about 1.6 min)

### Twelve steps

**ADA:** Let's try this with an invented team. They approve repair quotations. Their workflow has twelve steps, and four hundred quotations arrive each month.

They ask the questions for every step. Five steps stay, such as the budget check and the approvals. Three move outside, and they're all preparation, like reading the quotation. Two become an escalation and a script.

Two disappear. One was an email that nobody read. The other was a second approval by the same person. The process owner agreed first.

So seven steps leave the workflow, but only three go to another system.

### Count all the hours

**ADA:** Is it worth it? Before, reading and typing took nine minutes for each quotation. That's sixty hours a month.

After the change, a person checks the suggestion in four minutes. That's about twenty-seven hours. It looks as if thirty-three hours are saved.

But the service can't read forty of the quotations. That costs almost seven hours. And the new part needs ten hours of support. The honest total is about forty-three hours, so the real gain is nearly seventeen.

**CHALLENGER:** That's still a gain. So everybody should do it?

**ADA:** No. Take a smaller team with a hundred quotations a month. By hand, they need fifteen hours. With the new design and the same support, they need more than eighteen. They should stay with the old way.

That's why you calculate with your own volume. And always include the support, and the cases that the service can't handle.

## Part 7 (113 words, about 0.8 min)

### Where AI fits

**ADA:** AI can read a document and propose values. It can sort text into a fixed list, or show you records that look similar.

It shouldn't approve, and it shouldn't decide on a safety priority. An AI answer can be wrong and still sound certain. And a document can even contain instructions that try to steer the model. So every answer is a proposal, and you check it.

Before you buy anything, look at what you already have. Maximo Application Suite nine point two has AI functions of its own. Check IBM's official page for your release, and check prices with each vendor. We didn't confirm what drives the cost of the outside services.

## Part 8 (184 words, about 1.2 min)

### Tomorrow morning

**ADA:** Tomorrow morning, choose one workflow, and write down every step. Then sit with the person who does the work today. The process map shows what should happen. That person knows the phone call, the private list and the exception.

Mark the approvals, the status changes and the safety steps. They stay. Ask the owner about the steps that nobody seems to need. Then use the six questions on the rest.

If you move something, move one step at a time. Keep the old step switched off, not deleted, for a month. And write one line that says how to work without the new one.

The article on the SCAITECHS website has the full table, and a query for DB2 that looks for candidates. It wasn't run on a Maximo database, so test it on a reporting copy first.

### Close

**ADA:** You don't need fewer workflows. You need a reason for every step, and a place that fits the reason.

**NARRATION:** Thanks for watching. The team, the steps and the hours were invented. Check every setting on your own release, and test before you change a live workflow.
