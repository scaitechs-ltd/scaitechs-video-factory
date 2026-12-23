# From Workshop to Signed Design: Fit-Gap Analysis for EAM and CAFM: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1396. Estimated runtime at 150 wpm: 9:18 plus a 20 s end card.

## Part 1 (140 words, about 0.9 min)

### Hook

**NARRATION:** "We need an approval button."

Everybody in the workshop nods. Somebody writes it down. Four months later, there's a button. It's green, it's in the right place, and it works.

And nobody presses it. What they needed was for a supervisor to agree before the expensive jobs began. By the time anybody opened that screen, the job was already finished.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The story is invented, and the button is innocent. MRI Software isn't affiliated with SCAITECHS.

Products like IBM Maximo and MRI Evolution already do most of what an organisation needs. The skill is to find the part that they don't do, and to choose the cheapest safe answer for it. That's what we'll do today, from the first workshop to the signature.

## Part 2 (176 words, about 1.2 min)

### Ask for Tuesday

**MARK:** The first workshop sets the tone, so don't organise it by department. Organise it by the work. Reactive maintenance. Planned maintenance. Stock. Purchasing. Contracts.

In each one, you want a person who owns the process, and people who do it every day.

Then ask for a real example. Not "How does it work?" If you ask that, you'll hear how it's supposed to work. Ask, "What happened on Tuesday?"

Now you hear about the job that was raised without an asset, because nobody could find it in the list. Or the order that was approved in a corridor. Those exceptions are where most of your design effort will go. So be happy when they turn up early.

### Close the laptop

**CHALLENGER:** Shall we start with a demo of the new system? People like to see it.

**MARK:** They do, and that's the danger. If you show the screens too early, the conversation moves to the screens. "Can that field be blue?" And you never hear what the business needs.

Keep the demonstration out of the first round. Bring a pen instead.

## Part 3 (264 words, about 1.8 min)

### Two drawings

**MARK:** With that pen, you make two drawings.

The first is today. Who does what, and in which order, with one lane for each role. Show it to the same people at the next session, and let them correct it. If nobody corrects anything, they probably haven't looked.

The second is tomorrow. The same process, in the new system. The roles, the approvals, the status changes, and the points where another system takes over.

Now put them side by side. The difference between those two drawings is what your programme really delivers. And quite often, the biggest change isn't the software. It's that a decision moves from one person to another. Your sponsor should see that now, and not in the week of the training.

### A sentence that you can test

**MARK:** Then you write requirements. And here we meet our button again.

"Add an approval button" isn't a requirement. It's a solution, and somebody chose it too early.

Try this one. "Supervisors approve any reactive job above an agreed value, before the work starts."

You can test that. And it leaves the designer free. It could be a workflow, or a status, or something that the product does already.

Give each one a reference, an owner, a reason, and a priority. Must, should, could, or won't.

**CHALLENGER:** We did that. They're all "must".

**MARK:** Then you don't have priorities. You have a list. If nothing can wait, the plan has no room when something goes wrong. So push back, politely. Ask, "If this one came three months later, what would you do in the meantime?" You'll be surprised how often there's an answer.

## Part 4 (262 words, about 1.7 min)

### Five answers

**MARK:** Now take each requirement, and hold it against the product. This is the fit-gap analysis. And please don't answer with yes or no, because a yes can hide a lot of money.

There are five answers.

Fit. It works as delivered. You only set up your data.

Configure. You use the product's own tools. In Maximo, that's workflow, security groups, or the layout of a screen. In MRI Evolution, it's the set-up of processes and forms.

Extend. You use the doors that the product leaves open for you. Scripts, integration services and reports. The product's own code doesn't change.

Customise. You write your own code, or your own objects.

And gap. It isn't in this release. So you find a workaround, you change the process, or you wait.

### Where the money goes

**MARK:** The build cost goes up as you move from fit to customise. But look further. The support cost goes up as well, and you pay that one every year.

So whenever the answer is extend or customise, write one more sentence. Why don't the simpler answers work? It feels like bureaucracy on the day. At the next upgrade, somebody will read that sentence and know whether the custom code is still needed. Without it, they'll keep it, because they're afraid.

And test your answers on a real, working system. Don't trust anybody's memory of what a product does. Mine included.

Then show the sponsor the picture. Often, a handful of requirements causes most of the custom work. And when people see that, they sometimes say something wonderful. "Then perhaps we could change the process."

## Part 5 (254 words, about 1.7 min)

### One document, two readers

**MARK:** Everything that isn't a plain fit gets a specification. For a small change, it's short. For an integration, it's longer. But it always has two readers. The developer, who asks, "What do I build?" And the tester, who asks, "What do I have to prove?"

So use the same seven parts each time. The purpose, and what's not included. The process. The data. The screens. The rules, and who's allowed to do what. The integrations and reports. And the acceptance criteria. Those are the sentences that you can test, and each one belongs to a requirement.

If you work in sprints, cut it into user stories, and put those in Jira or Azure DevOps. But keep the specification. A story tells you about one piece of work. The specification tells you why all the pieces belong together.

### The signature

**MARK:** And then somebody has to sign.

If you send three hundred pages and ask for one signature, two things can happen. Nothing comes back. Or it comes back in ten minutes, and that's worse.

Ask for one area at a time. Walk through it with the owner. Review it with the person who leads the build. Then sign that part.

**CHALLENGER:** And after the signature, nothing changes any more?

**MARK:** Of course it changes. A signature isn't a wall. It's a starting line. It means that from now on, every change says what's changing, why, what it does to the build and the tests, and who agreed. That's all. But it's the difference between a change and a surprise.

## Part 6 (300 words, about 2.0 min)

### One thread

**MARK:** There's one more thing, and it's the least glamorous table in the whole project. It's called a traceability matrix. Think of it as a thread.

At one end, there's the requirement. Approve reactive jobs above an agreed value. The thread goes to the step in the process. Then to the answer, which was configure. Then to the specification, to the workflow that somebody changed, and at the far end, to a test. A job above the value waits for approval.

Pull on any point, and you can see both ends.

At the end of user testing, your sponsor will ask the only question that matters. "Did we get everything that we agreed?" With the thread, you can answer in a minute. And you can show what was moved to the next release, so nobody thinks that it was forgotten.

### Try it on one

**MARK:** Here's something that you can do this week, even if your project started long ago.

Take one requirement from your list. Choose one that begins with "add", or one that asks for a button. And rewrite it. Who needs what to happen, and before what?

Then ask which of the five answers fits it, and which test would prove it.

If you can't find the test, you've found something more useful. It was never a requirement.

### Close

**MARK:** The article is on the SCAITECHS website, with the five answers, the seven parts of a specification, and the checklist for the end of the design.

As for the green button, they took it out in the end. The workflow now stops the job until the supervisor agrees. Nobody has to go looking for a button, and nobody has complained.

**NARRATION:** Thanks for watching. The workshop and the button were invented. Test every answer on your own release of the product before you design around it.
