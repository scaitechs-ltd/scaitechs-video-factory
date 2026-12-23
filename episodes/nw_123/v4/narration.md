# Data Migration Requirements for EAM and CAFM: A Checklist That Asks the Right Questions: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1560. Estimated runtime at 150 wpm: 10:24 plus a 20 s end card.

## Part 1 (138 words, about 0.9 min)

### Hook

**NARRATION:** The van is outside. It's raining. Two men are standing in the hall of a new house, holding a piano.

One of them asks a very simple question. "Where does this go?"

The family look at each other. Everybody thought that somebody else had decided.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The family and the piano are invented. Every example in this film is invented too.

A data migration is a house move with fewer boxes and more meetings. You're moving assets, buildings, contracts and years of work from one system to another. And the questions that hurt on the last night are nearly always questions that somebody could have asked in the first month.

So let's ask them now, while nobody is holding a piano.

## Part 2 (175 words, about 1.2 min)

### An answer isn't enough

**MARK:** First, a small rule about answers. An answer that lives in somebody's memory isn't a requirement.

So take a question. Write down the answer that you agreed. Give it a number and an owner. That's your requirement. Then add one more thing, the acceptance test. How will you prove that it was done?

Let's try one. The question is, "How much history moves?" The answer is, "Closed work from an agreed number of years." The owner is the person who leads maintenance. And the test? Look at the oldest closed job in the new system, and check its date.

Now it's something that you can check. And you look at the whole list again at every trial load, because people change their minds, and that's allowed.

**CHALLENGER:** We're a small team. Do we really need all of this?

**MARK:** Not every line. A small migration can answer several questions in one sentence. What matters is that you considered each one, and wrote the answer down. "It doesn't apply to us" is a perfectly good answer. Silence isn't.

## Part 3 (256 words, about 1.7 min)

### What's coming with us?

**MARK:** So, what goes into the van?

Start with the sources. Everybody remembers the big system. Then you ask, "Where's the real list of assets?" And there's a pause. And somebody says, "Well, there's a spreadsheet."

There's often a spreadsheet. Or a little local database that one person looks after. If that's where the truth lives, it's in scope, and it needs to be on your list.

Then go through the kinds of data. Locations and assets, of course. But also maintenance plans, contracts, suppliers, stock, and the work that's still open. For each one, ask whether it moves.

And then ask about history. How much of it moves, and what happens to the rest? Don't make one rule for everything. Closed work orders and closed purchase orders can have different rules, because different people need them.

And ask one more question, which most lists forget. What stays behind, and who agreed to that? I'd like a name, please.

### Who can say yes?

**MARK:** Names are the second part of this.

For each kind of data, there's a business owner. And I mean a person with the authority to say, "Yes, I accept this rule," or, "Yes, I accept this exception."

Somebody else may provide the data, and somebody has to confirm that it's complete. And one person approves the final load for go-live.

**CHALLENGER:** The project team can decide those things, can't they?

**MARK:** They can prepare the decision. But if a rule says that some assets won't move, the person who looks after those assets should hear it before the van leaves.

## Part 4 (350 words, about 2.3 min)

### Rules first, code later

**MARK:** Now we come to the part where people want to start programming. Hold them back for one more week.

You need one mapping specification. One. It has versions, and it goes from each source field to its target field. If there are two copies, there are two truths, and the code will follow the wrong one.

Codes need special care. Statuses, priorities, asset types, trades. Put the translations into simple tables that the business can read. A maintenance manager can look at a table and say, "No, urgent doesn't mean that here." The same manager can't say that about a script.

And ask how the new keys are made, and how the links survive. A pump that arrives without its building is only half a pump. So how will you build the tree of sites, buildings, floors and rooms, and how will you check it?

### The value that has no home

**MARK:** Then there's my favourite question. What happens to a value that you can't map?

Imagine that the old system has a priority called "ask Brian". The new system doesn't have a Brian.

You've got three choices. You can give it a default, an agreed standard value. The load continues, but the real meaning can disappear, quietly.

You can reject the record, with a reason. Now the problem is visible, but the record isn't there.

Or you can hold it, until the owner decides. Nothing is lost. But the owner has to answer in time, and owners are busy people.

None of these is wrong. What's wrong is finding out at midnight that a programmer had to choose for you.

### How clean is clean enough?

**MARK:** The same goes for quality. Which fields must be filled? Which codes are valid? What counts as a duplicate? And what about orphans, which are records whose parent doesn't exist?

Then the harder question. What's good enough to go live? Agree a limit for each kind of data and for each rule.

And who does the repairs, and where? In the old system, on the way, or in the new system after the load? Whichever you choose, record each problem, and follow it until it's closed.

## Part 5 (198 words, about 1.3 min)

### Prove it

**MARK:** Let's say that the load has finished. Everybody's smiling. How do you know that it worked?

**CHALLENGER:** There were no errors.

**MARK:** That's nice to hear. It isn't proof.

Decide now which counts and totals show that everything arrived. For each site, for each type, for each status. Then decide which samples show that it's correct, and how big those samples are. A count tells you that all the boxes are in the house. A sample tells you whether the plates are broken.

And what does the business sign, and on what evidence? Keep the results somewhere safe, so that an auditor can see them later.

### Practise the move

**MARK:** With furniture, you can't have a rehearsal. With data, you can. So use it.

How many trial loads will you do? And what must each one prove? If two trials prove the same thing, perhaps you only needed one.

At least once, ask for a full rehearsal, with as much data as production, and a clock running from start to finish. People are often surprised by the clock.

And ask whether the scripts can run again without somebody doing a small step by hand. The small step is always the one that gets forgotten.

## Part 6 (299 words, about 2.0 min)

### The night itself

**MARK:** So now it's the night. The old system is frozen. But the building isn't. A tap still leaks at two in the morning. How do you capture that work while the system is closed?

Then the late changes. Between your last trial and tonight, people carried on working. Those changes are called the delta. How will you bring them over?

And then the biggest question of the night. Go, or no-go? What's the decision based on, and who makes it?

**CHALLENGER:** We'll see how it looks on the night.

**MARK:** On the night, everybody will be tired, and everybody will want to go home. Write it down beforehand. And write down the fallback too, for a load that fails halfway. Halfway is a very uncomfortable place to start thinking.

### The months after

**MARK:** Then you're live. There's a period of extra support, called hypercare. How long does it last for data problems, and who owns the fixes?

And what happens to the old system? Do people keep a read-only view? Do you build an archive? Or do you switch it off?

And which of your quality checks stay, as part of a normal week? It would be a pity to clean everything once, and then never look again.

### Copies are real data

**MARK:** There's one thread that runs through all of this, from the first day. The copies.

An extract holds real data. So does a test system. Real names, sometimes, and real phone numbers. So ask which data is personal or sensitive, and how it's protected on the way. Ask whether the test systems need masking. And ask how long the extracts are kept, and who deletes them.

The article links to the UK regulator's page on data minimisation. What it means for your own project is a question for your data protection people, and not for a film.

## Part 7 (144 words, about 1.0 min)

### Three questions, one coffee

**MARK:** This week, don't try to answer everything. Take three questions to one short meeting.

Where's the real asset list? Who can say yes for each kind of data? And what happens to a value that we can't map?

Write down the answers, each with a name beside it. If one of them has no name, you've found the most useful thing on your list. A gap like that is cheap today, and expensive after go-live.

### Close

**MARK:** The article is on the SCAITECHS website, with the full checklist, from the scope to the months after go-live.

And the piano? It went into the front room, in the end. They measured the door first. Next time, they'll measure it before the van arrives.

**NARRATION:** Thanks for watching. The people, the examples and the piano were invented. Your own project, contracts and data protection advisers decide what you need.
