# Workflow, Automation Script, Escalation or AI Agent?: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; API = "A P I"; MCP = "M C P"; DB2 = "D B two"; SQL SERVER = "sequel server"; ORACLE is read as a word; AI = "A I". Read at about 150 words a minute.

Spoken words: 1437. Estimated runtime at 150 wpm: 9:35 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)

### Hook

**NARRATION:** "We need a workflow for this." It's a common request in a Maximo team, and often it isn't true.

What people often mean is, "Make this happen by itself." And in Maximo, that can be four different things.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The examples are invented.

You'll learn how to choose between a workflow, an automation script, an escalation and an AI agent. We'll use five questions in a fixed order. And you'll see how to recognise a rule that lives in the wrong place.

## Part 2 (188 words, about 1.3 min)

### Four tools

**ADA:** Let's meet the four.

A workflow is for a decision. A person must say yes or no, and you need proof.

An automation script is for a fixed rule. It runs at the moment when something changes.

An escalation is for time. It's a check that runs on a schedule, looks for records that match a condition, and acts on them.

And an AI agent is for open questions. The input is free text, or nobody knows the path in advance. It chooses its own next step. So use it only where a mistake is easy to undo.

### Choose your failure

**ADA:** Here's a useful way to compare them. Ask how each one fails.

A workflow fails by waiting. A script fails with an error when somebody saves. An escalation fails by acting on too many records. Its first run also includes all the old ones, so count them before you switch it on. And an agent fails with an answer that's wrong, but sounds right.

Choose the failure that you can live with. And if two tools can do the job, take the simpler one, the one your team can explain.

## Part 3 (138 words, about 0.9 min)

### Before the questions

**ADA:** Before you choose any of them, ask if standard configuration can do it. A default value or a required field needs no code at all.

### Five questions

**ADA:** If it can't, ask five questions, and stop at the first yes.

Must a person approve or sign? Then it's a workflow. This question always comes first, because it protects the approval.

Is it about time? Then it's an escalation.

Is the rule fixed, and is the data in Maximo? Then it's a script.

Is another system involved? Then you need integration, with a queue and a list of errors.

And finally, is the input free text, and is a mistake cheap? Then think about AI.

**CHALLENGER:** What if I get five times no?

**ADA:** Then stop. Perhaps you need a better form or a clearer rule. Perhaps the task shouldn't be automated at all.

## Part 4 (217 words, about 1.4 min)

### Real requests

**ADA:** Let's try some requests.

"Approve a purchase above the limit." A person decides, so it's a workflow.

"Fill in the cost centre from the asset." That's a fixed rule at the moment of entry. It's a script.

"Remind us when a job makes no progress for three days." That's time, so it's an escalation.

"Close completed work after thirty days." Time again. But be careful, because closing is hard to undo. Count the records first. Check that costs, receipts and invoices are complete. And try it on a few records in a test system.

"Block the save when two dates conflict." The user must be stopped at once, so that's a script.

"Release a permit, or an isolation." That's a workflow with a competent person, always. A mistake there can hurt people.

### A suggestion isn't an agent

**ADA:** Now this one. "Sort the requests that people write in their own words." There are many ways to say the same thing, so AI can help.

**CHALLENGER:** Good, so we need an agent?

**ADA:** Probably not. You need an AI suggestion. It gives one answer to one fixed question. An agent chooses its own steps, and uses tools to carry them out.

Many teams ask for an agent when a suggestion is enough. And a suggestion is easier to test, because the task is always the same.

## Part 5 (206 words, about 1.4 min)

### Rules in the wrong home

**ADA:** Perhaps you already have a lot of automation. Then look for rules that live in the wrong home.

You find a workflow where nobody ever acts. It only sets a value, so it should be a script or an escalation.

You find a workflow that waits, checks, and waits again. That's a timer, and a timer is an escalation.

You find an escalation that runs every minute. It's trying to be an event. A script may be the better home.

You find a script that calls a slow outside service at every save. Now your users wait for a stranger. Put a queue in between.

And you find an agent that applies a fixed limit. There, you're paying for doubt.

### Two tools, one field

**ADA:** The strangest problem comes when two tools change the same field. A script sets the priority when the record is saved. An escalation changes it at night. In the morning, users see a value that moves by itself.

So give every field one owner, and write it down.

**CHALLENGER:** We have hundreds of rules. Nobody knows them all.

**ADA:** That's normal, and it's why a register helps. Start with one object. You don't have to repair everything. You only have to see which rules touch the same field.

## Part 6 (131 words, about 0.9 min)

### One leader

**ADA:** Real processes often need more than one tool. That's fine, if one of them leads. For approvals, the workflow leads, and the others help.

Here's an invented team of twenty people, with nine hundred requests a month. Their first idea was one agent for everything.

Then they wrote down the five jobs that the agent should do. Filling in the known fields was a fixed rule. The approval needed a supervisor. The reminder after two days was about time. Sending the order to finance was integration.

Only one job really needed AI, and that was suggesting the class from the text. If the AI is down, the supervisor chooses the class, and work goes on.

It's also easier to test. Only that one part needs a test set of real texts.

## Part 7 (264 words, about 1.8 min)

### What changes with agents

**ADA:** So is there a place for agents? Yes. "Which pumps failed most this year?" is a good question for an agent that can only read. The question is new each time, and nothing gets changed.

With Maximo Application Suite nine point two, agents can come closer. Its functions can be offered to them through something called the Maximo MCP server. A partner's documentation says that scripts can be published as tools, and also workflows where no person has to act. We haven't confirmed that with IBM. So check the official page for your release.

That changes how you look at old scripts. A script that was written for one screen may get values that nobody expected. It may run with more rights than the person who asks. And an agent may call it twice.

### The right to approve

**CHALLENGER:** But an agent can't approve anything, can it? The approval is in the workflow.

**ADA:** Don't rely on that. IBM's guide shows how a program can accept or reject an assignment of the user it signs in with. So if an agent works with your sign-in, it can use your right to approve.

Give the agent its own user, and never send assignments to that user. Keep two kinds of call away from it: completing an assignment, and changing a status to approved. Then test that both are refused.

The built-in Maximo Assistant can also change records in nine point two. So review your security groups before the first pilot.

And before an agent writes anything, ask a person. A hint that says "this tool is dangerous" is not a control.

## Part 8 (196 words, about 1.3 min)

### Tomorrow morning

**ADA:** Tomorrow morning, choose one object, for example work orders, and start a small register. Write one row for each rule that you find. What's its name, which field does it change, what starts it, and who owns it?

Look for two rules on the same field. Look for a workflow where nobody acts. Those are your first repairs. And check that each rule has an owner who can switch it off.

And when the next person asks for a workflow, don't open the designer yet. Ask who has to approve. If the answer is nobody, go on to the next question.

The article on the SCAITECHS website has the table with twelve requests. It also has a query for DB2, ORACLE and SQL SERVER that starts the register. It wasn't run on a Maximo database, so use a reporting copy and check the names first.

### Close

**ADA:** Use a person for the decision, a script for the rule, and an escalation for the clock. Keep AI for the questions that are really open.

**NARRATION:** Thanks for watching. The team, the requests and the numbers were invented. Test every rule on your own release before it changes a live record.
