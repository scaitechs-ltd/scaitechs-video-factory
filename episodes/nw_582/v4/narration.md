# Maximo, CAFM and Foundry: Ways to Connect Them, Pros and Cons: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M"; API = "A P I"; MRI = "M R I"; SQL = "sequel"; DB2 = "D B two"; IBM = "I B M". Read at about 150 words a minute.

Spoken words: 1450. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (108 words, about 0.7 min)
### Hook

**NARRATION:** Two people correct the same pump on the same morning. One does it in the maintenance system. The other does it on a new screen, in another system.

Now the pump has two locations. It hasn't moved.

**ADA:** I'm Ada, an AI-generated presenter.

The pump, the jobs and the teams in this film are invented. But the question is real. When two systems are connected, which one is right?

After ten minutes, you'll be able to compare four ways to connect a maintenance system to Palantir Foundry. You'll know who should own each value, and how to write back with care. And you'll know what to ask about licences.

## Part 2 (164 words, about 1.1 min)
### What has to travel?

**ADA:** On one side, there's IBM Maximo, or a CAFM system such as MRI Evolution. It runs the daily work: assets, jobs and people.

On the other side, there's Foundry. It joins data from many systems, and lets teams build applications on it.

Our planner wants one screen. It shows pump P-101 at Site North, its open job 5001, and its sensor values.

Ask first. Does the planner only want to look, or also to change something?

Looking means that data travels one way. That's the simpler case. Changing means that a decision in Foundry comes back, and alters job 5001 in the maintenance system. That needs more care, more tests, and perhaps more licences.

A word about the source. The product facts are the vendors' own descriptions, as we read them in December 2026. Check them in your own system. SCAITECHS is independent, and is not a partner of Palantir. There's a public debate about Palantir and some public projects, and we take no side.

## Part 3 (238 words, about 1.6 min)
### Four roads

**ADA:** There are four roads between them. The first is files. One system writes a file, and the other collects it. Both sides can keep a copy, so a problem is easy to study. But the data is always some hours old. Agree what happens when a file is late, empty, or sent twice.

The second is a database link. It's good for history and big tables, but use it for reading only, because it skips the business rules. Read from a copy of the database if you can. Otherwise, one heavy query can slow down the people at work. And test the link at every upgrade, because a new version can change the tables.

The third is an API, a door for programs. One system asks, and the other answers. The application normally checks the rights and the rules, as it does for a person. Test that with your own set-up. For large extracts, this road is slow.

The fourth is events. A job changes, and the maintenance system sends a message. It's fast, and only the change travels. But messages can arrive twice, or in the wrong order. The receiver has to handle that.

**CHALLENGER:** Which one is the best?

**ADA:** For what? For a weekly report, a file is fine. For a few records that go back, take the API. Many teams mix them. A bulk load brings the history, and then events or an API bring the changes.

## Part 4 (139 words, about 0.9 min)
### What the vendors write

**CHALLENGER:** Isn't there simply a ready connector for Maximo?

**ADA:** We looked in two of Palantir's lists, and we didn't find Maximo by name. That doesn't prove that none exists. So ask.

The lists do name the databases that Maximo can run on. DB2, ORACLE and SQL SERVER. For those three, Palantir also describes a method called change data capture. It reads the changes from the log of the database.

Two things to know. Somebody must switch it on in the source database. And it starts from now. The history needs a separate load.

For MRI Evolution, we read the supplier's entry in a UK government catalogue. It says that an API with documentation exists. It also says that there's no test environment for that API. The entry is general, and your contract may differ. So ask how you can test safely.

## Part 5 (375 words, about 2.5 min)
### One master for each value

**ADA:** Now, back to our pump with two locations.

The cure is one word, the master. The master is the system where a value may be changed. All the others hold a copy.

Take our pump. Its location? The maintenance system is the master, and Foundry shows a copy. The job status? The maintenance system again, but Foundry may ask for a change. The sensor values? The sensor system. And the risk score? That one belongs to Foundry, because it's calculated there.

Decide this for each field, not only for each table. Write it down, and compare both sides every day.

### The front door

**ADA:** If you do write back, use the front door. That's the API, where the application's rules, rights and history normally apply.

**CHALLENGER:** But Foundry can send rows to a database. Isn't that quicker?

**ADA:** It's fast. One invented team tried it, with a new job status. The test looked good.

But the application never saw the change. The history had no entry, and the closing checks didn't run. So they stopped the writing. They compared both systems, and corrected the jobs through the application. After that, they used the API, for one status only, with a supervisor's approval.

That can happen with any tool that writes straight into the tables, not only for Foundry. Interface tables made for this purpose are a different case.

### Four things that go wrong

**ADA:** Before the first test, find an answer to four risks.

Half a change. One side succeeds, and the other fails. Palantir describes a type of message, called "writeback", that calls the outside system first. If that call fails, nothing changes in Foundry. But the call can also work, and then the change in Foundry fails.

Sent twice. After a timeout, nobody knows whether the first message arrived. So give each request its own number.

A loop. A change goes to Maximo, comes back as an event, and starts again. Mark where each change came from.

And a lost name. All the changes appear under one technical user. Send the name of the person who approved, if your privacy rules allow it.

If an AI assistant suggests the change, let a person approve it. And a status on a screen doesn't prove that a pump is safe to work on. A competent person decides that on site.

## Part 6 (274 words, about 1.8 min)
### The question about licences

**CHALLENGER:** We'd use one technical account. So that's one licence, isn't it?

**ADA:** Don't count on it. One account can stand for many people, and suppliers often look at the people behind it. It's called indirect access.

IBM's licensing guide for Maximo Application Suite, version 9.1, gives a useful picture. This is our short summary, not a licence opinion.

Taking data out only for reporting, with no updates back, needs no user licence. But people who use another application to update work orders or assets that Maximo owns need a licence.

The guide has exceptions, and we didn't check version 9.2. So read the guide for your own version, and ask IBM in writing.

The step from reading to writing can change the bill.

Ask the others in writing too. Does the database licence allow access from another product? How does Palantir measure loads, storage and computing? What does a load every five minutes cost, compared with one a day? And who repairs the link after an upgrade, and how fast?

### When to leave it

**ADA:** Sometimes the best link is the one you don't build.

Perhaps a contract or a security rule says no. For one report from one system, a reporting tool may be enough. If the keys in your data are weak, repair them first. If the system will be replaced soon, wait, or use simple files.

And if nobody can say who will act differently, don't start.

One legal point. Work orders can hold names. In the United Kingdom and the European Union, the GDPR applies to them. Send only the fields that you need, and ask in which country each copy is stored. Elsewhere, rules differ.

## Part 7 (152 words, about 1.0 min)
### Tomorrow morning

**ADA:** One invented team took its time. For three months, they only read data. Every morning, they compared the number of open jobs on both sides.

They waited until the two sides had agreed for four weeks. Only then did they add one write-back action. Not exciting, and that's the beauty of it.

So tomorrow morning, take one sheet of paper, and one asset. Write down five of its fields. Beside each one, write the system where that value may be changed.

If you write two names beside one of them, you've found the place to start.

### Close

**ADA:** One master for each value. Reading first. And writing only through the front door.

**NARRATION:** Thanks for watching. The pump, the jobs and the teams were invented. This is general information, not legal advice or a licence opinion. Products, licences and rules change, so check the current pages. The sources are with the article on the SCAITECHS website.
