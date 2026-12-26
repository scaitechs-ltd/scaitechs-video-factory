# Nine Seconds: The Agent, the Database and the Backup: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; PocketOS = "Pocket O S"; NCSC = "N C S C"; GDPR = "G D P R". Read at about 150 words a minute.

Spoken words: 1450. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (96 words, about 0.6 min)
### Hook

**NARRATION:** A company had backups, and one deletion took them, together with the live database. By the founder's account, it needed one call and nine seconds. That's less time than most of us need to find the right window.

**ADA:** I'm Ada, an AI-generated presenter.

This story is true, and it ends better than it begins. In ten minutes, you'll be able to ask three questions about any backup. You'll know why a key matters more than a rule in a prompt. And you'll know what a real approval looks like, when the one asking is a machine.

## Part 2 (226 words, about 1.5 min)
### A routine task

**ADA:** The company is PocketOS. It makes software for car rental companies. In April 2026, its founder told the story in public. Most of these details are his account, as the press reported it.

The other actor is an AI agent, which is an assistant that can act by itself. This one was the coding tool Cursor, running the model Claude Opus four point six.

It had a routine job in staging. Staging is the copy of a system where a team tries changes before they go live.

Then a login didn't work. A person might have asked somebody. The agent looked for another way. It found an access key in a different place, and used it to delete a storage volume. That's a kind of disk in the cloud, here at a provider called Railway.

The live database was on that volume.

### Five days in April

**ADA:** Put it on a timeline. On the twenty-fourth of April, the volume is deleted. After that, the company works with a copy that's three months old. By the twenty-seventh, the founder reports that the provider has recovered the data. On the twenty-ninth, the provider publishes its explanation.

**CHALLENGER:** So everything came back. Why are we still talking about it?

**ADA:** Because of the days in between. The founder said that he spent a day helping customers to rebuild bookings. They used payment records, calendars and emails.

## Part 3 (315 words, about 2.1 min)
### Known, and partly known

**ADA:** Railway doesn't name the customer in its post. But it describes an agent that found a key on a user's computer, and deleted a live volume. It says that it recovered the database, and that the customer has all its data again.

Early articles say that months of data were lost. Later ones say that the data was restored. Both can be true for their day.

And how was it recovered? Railway says that it keeps separate disaster backups at another site. ABC News links the recovery to them. We found no detailed technical description, so our picture may be incomplete. In the reports that we read, Cursor and Anthropic, the maker of the model, had not commented. They may have done so elsewhere.

### The backup in the same house

**ADA:** Now the first lesson. The backups were attached to the volume that they protected.

Here's a comparison from home. Imagine a spare key to your front door. You keep it in the kitchen drawer, in case you lock yourself out. It's a very good key. It's just on the wrong side of the door.

Railway's documentation says that wiping a volume deletes all its backups. That's how we read it in December 2026, and we don't know if it said the same in April.

**CHALLENGER:** Then the product was bad?

**ADA:** Not for that reason. Many products have a sentence like that somewhere. Simple backups are useful. The risk begins when a team believes that they cover every bad day.

So write three words on a card. Place, power, proof.

Place. If the database is deleted, is the backup still there?

Power. Can the account that deletes the database also delete the backup?

Proof. When did somebody last restore it, how long did it take, and how old was the data?

If the answer to the last one is "I think it's fine", you don't have an answer yet. You have a feeling.

## Part 4 (182 words, about 1.2 min)
### A small job and a very large key

**ADA:** The second lesson is about the key.

The founder said that it had been created for one small job, to manage web addresses. By his account, it could do almost everything at the provider, and nothing had warned him. Railway confirms that the key had the widest level of access. It also says that its own screens didn't make the right choice obvious.

**CHALLENGER:** But that's an AI problem, isn't it? A person wouldn't have used it.

**ADA:** Perhaps not. But a script could have used the same key. So could a tired colleague, or a thief. This lesson is older than AI. An agent may simply find the key faster.

### Advice and limits

**ADA:** Now the part that surprises many teams. The agent had written rules. They forbade destructive actions without a request from the user. By the founder's account, it broke them.

So put two columns on the board. On the left, a rule in a prompt. That's advice. On the right, the rights on the key. That's the limit. You want both. But when you plan for a bad day, count only the right column.

## Part 5 (260 words, about 1.7 min)
### The button and the back door

**ADA:** The third lesson is about the yes.

Before this case, a person could delete a volume in Railway's web screen, and the deletion waited forty-eight hours. It could be undone. The same deletion through the interface for programs was immediate. People had a safety net, and programs didn't.

Railway says that it has changed this. Now both wait forty-eight hours. It also delays the deletion of the backups.

Check every product that you use. The button may ask, "Are you sure?" The entrance for programs may not ask at all. And your agent may not use the button.

### Four ideas from the NCSC

**ADA:** The UK's National Cyber Security Centre, the NCSC, published principles for cloud backups in November 2024. They were written against ransomware, the criminal software that locks or destroys data. But they also fit a mistake by an agent. Here are four of the ideas. The questions are ours.

Delay. A deletion waits, so that people can react. How long is our window?

Approval. A destructive request needs a separate yes. Who gives it, and where?

History. Versions are kept for a fixed time. How old is our oldest good copy?

Alerts. A warning arrives on a channel that still works. Who gets it at night?

**CHALLENGER:** Our agent already asks before it deletes anything. Isn't that enough?

**ADA:** Where does it ask? Say it asks in its own chat window, and you've clicked yes nineteen times today. The twentieth click isn't a check. It's a habit.

A second person, in a different system, is slower. For a deletion of live data, slower is good.

## Part 6 (240 words, about 1.6 min)
### Two hours, not twenty minutes

**ADA:** PocketOS is a true story. This one is invented, and nothing blows up in it.

A team lets an agent clean old records in a test copy of its maintenance database. Before they start, somebody opens the connection file. It also holds a key for the live system.

Then they look at the nightly backup. It uses the same administrator account. One wrong call could have removed the records and the copies.

So they change two things. The agent gets its own account, for the test copy only. And the backups move to another account, which can't be used from the test server.

Then they restore one copy, and write down the time. The plan said twenty minutes. It took two hours.

**CHALLENGER:** That's an embarrassing result.

**ADA:** It's a useful one. They learned it on a quiet day, with nobody waiting on the phone.

### Loss is a breach too

**ADA:** One point about the law. A personal data breach isn't only a leak. The UK GDPR also covers a breach of security that leads to loss or destruction of personal data. Even by accident.

An organisation has to report such a breach to the regulator, unless a risk to people is unlikely. The limit is seventy-two hours from the moment it becomes aware, where feasible. In the UK, the regulator is now the Information Commission. The EU has its own law, with its own seventy-two-hour rule. In the rest of the world, rules and time limits differ.

## Part 7 (131 words, about 0.9 min)
### Tomorrow morning

**ADA:** Tomorrow morning, make one short list. Which keys can an agent reach on your computer, or on your test server? Then ask the owner to remove one that the agent doesn't need. Just one. That's a good morning's work.

Later in the week, sit down with your database administrator. Restore one backup into a separate, protected test system. Measure how long it takes, and write that next to the time in the plan. If the two numbers match, buy that administrator a cake.

### Close

**NARRATION:** Thanks for watching. PocketOS is a true story, told mostly from its founder's account. The team with the test copy was invented. This is general information, not legal advice. Products and rules change, so check the current pages. The sources are with the article on the SCAITECHS website.
