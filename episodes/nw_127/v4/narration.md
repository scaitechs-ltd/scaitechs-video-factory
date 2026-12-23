# Keeping Unmigrated Maximo Data Available After the Move to Evolution: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1577. Estimated runtime at 150 wpm: 10:31 plus a 20 s end card.

## Part 1 (134 words, about 0.9 min)

### Hook

**NARRATION:** A claims handler needs one inspection certificate. Only one. It's for a lift.

"No problem," says the team. "We kept everything."

And they had. They open the folder, and there they are. Nineteen thousand files. And every one of them has a number for a name.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The lift, the claim and the nineteen thousand files are invented. This film is about a move to MRI Evolution, and MRI Software isn't affiliated with SCAITECHS.

That team had kept the data. They hadn't kept a way to find it. And those are two different jobs. So what do you do with the Maximo data that doesn't move? How do people reach it, and when can it finally go?

## Part 2 (199 words, about 1.3 min)

### "For now"

**MARK:** Every migration leaves something behind. Some of it on purpose, like closed work that's older than the limit you agreed. Some of it because moving it would cost more than it's worth.

But the questions keep coming. An engineer wants the repair history of a chiller. An auditor wants the papers behind an argument with a supplier.

And if nobody has a plan, somebody says two dangerous words. "Let's keep Maximo running, for now."

"For now" can last for years. With servers, licences and support that nobody put in the budget.

### Who's going to ask?

**MARK:** So make a list, while you're still deciding what moves. Put it in the same document. What stays behind? Old work. Closed purchasing. Assets that were removed, but have a history. Long descriptions, attachments, audit records.

Then, beside each line, write who will ask for it, and why.

**CHALLENGER:** Shouldn't we start with how much data there is?

**MARK:** Everybody does. But the size matters much less than the person. An engineer who needs an answer every week, and a lawyer who may ask once in five years, need two very different doors.

And if nobody can imagine who would ask, that's an answer too. Perhaps you don't keep it.

## Part 3 (241 words, about 1.6 min)

### A cellar, a shop and a door

**MARK:** Now you can build it. And the trick is to keep the data apart from the ways into it.

Think of an old wine shop. There's a cellar, where everything is stored. There's a shop, where the bottles have labels that people can read. And there are doors.

The cellar is a read-only copy of the Maximo database. You take it after the final extract, and you remove the right to change anything. It's your safety net. If you forgot something, it's still down there.

The shop is a small reporting store. Maximo's internal structure becomes something a normal person can understand. The history of an asset. The history of the work. The purchasing. With real statuses, real site names and readable dates.

And the doors are the ways in. A set of reports. A search box. A request form. You don't need all of them. There are seven building blocks in the article, and most organisations use three or four.

If you change a door one day, you don't touch the cellar.

### Mind the licence

**MARK:** One warning before you copy the database. A copy still needs a database engine, and that engine still needs its licence.

And IBM's published licensing information says that technical ways of reaching Maximo data, outside its own screens, require a Maximo entitlement. Does that apply to a read-only archive, after the application is retired? It depends on your agreement. So confirm it with IBM. This isn't legal advice.

## Part 4 (310 words, about 2.1 min)

### The cheapest good idea

**MARK:** Now for the most useful step in the whole film. And it costs very little.

Carry the old Maximo key into every record that you migrate. For an asset, that's the site and the asset number. For a location, the site and the location code. For open work, the site and the work order number.

Here's why. An engineer opens a chiller in Evolution. There's a small field with the old reference. She copies it, opens the history report, and pastes it in. And there they are. All the old repairs, for the same chiller.

Put it in a field that people can see, and that reports can filter on.

**CHALLENGER:** Can't she just click on it?

**MARK:** Perhaps. A link that you can click depends on your version and your configuration. So ask MRI what yours allows. But copy, paste and a search box work everywhere.

There's another number, too. Maximo has an internal identifier for each record. Don't show it to people, because it means nothing to them. But keep it in the reporting store. The long descriptions and the attachments are tied to it.

### Nineteen thousand numbers

**MARK:** And that brings us back to our folder.

When you copy the attachments, you need more than the files. You need an index. Which record does this belong to? What's its title? Where was it before, and where is it now? Without that, a folder of numbered files is just a very tidy mess.

For the long descriptions, take out the formatting, and save them as plain text. Do it the same way every time.

Then put a text search over the descriptions and the index. It answers a surprising number of questions that begin with, "Do we have anything on..." And nobody has to write a query. But protect it like the reports. A good search box is good for curious people as well.

## Part 5 (147 words, about 1.0 min)

### The rare question

**MARK:** You can't build a report for everything, and you shouldn't try. Some questions come once.

For those, offer a small service. Somebody fills in a short form. Who are you, which record or which period, why, and by when? Then somebody checks the role and the reason. A named team looks in the cellar. The answer goes back through a secure channel. And everything is written in a log.

Agree how many working days it takes, with a faster lane for urgent things.

**CHALLENGER:** That sounds like a lot of paperwork for one old record.

**MARK:** It's four questions. And the log earns its living. An auditor can read it. And it tells you what people really need. If the same question comes again and again, build a report for it. If nobody has asked about something for a long time, remember that when you review what to keep.

## Part 6 (362 words, about 2.4 min)

### Old data is still data

**MARK:** Now a serious point. An archive isn't a place where the law stops.

Names in work logs. Phone numbers on service requests. The history of who logged in. If your archive holds personal data, UK GDPR applies to it in full.

Under its storage limitation principle, you can't keep personal data for longer than you need it. The ICO, the UK regulator, expects a documented period for each category, and a review at the end. Then the data is erased, or made anonymous.

And "just in case" isn't a valid reason to keep it for ever.

So design for that from the first day. Leave out what nobody needs, such as temporary tables. Set the time limit for each category, and not for the whole database. Work history may have to stay for the life of an asset. Labour records may need a much shorter time. At the agreed point, replace the names with a role, or with a neutral value.

Give access by role, and log it. Engineers see assets and work. Finance sees purchasing. Only the request team goes down to the cellar.

And when you delete, delete everywhere. The archive copy, the reporting store and the exported files. The ICO's records toolkit suggests clearing the backups, too, and keeping a record of what was destroyed.

I'm giving you the principle here, not your answer. Which periods are right for your own records is a decision for your data protection lead, or a lawyer.

### Give it two owners

**MARK:** All of this has a running cost. Storage, reports, people who answer requests. So give it two names. A business owner, usually the person who owns the asset data in Evolution. And a technical owner.

**CHALLENGER:** Can't the IT team simply own it?

**MARK:** They can own the machine. They can't decide whether an inspection record still matters.

Without those two names, your neat little archive becomes the next system that nobody dares to switch off. And then we'd have to make this film again.

Before the cut-over, count what's in the archive, and compare it with the source. Treat it like any other load. Once Maximo has gone, it may be the only copy that you have.

## Part 7 (184 words, about 1.2 min)

### One file, one stopwatch

**MARK:** Here's something to try this week, while Maximo is still running. Choose one attachment that a lawyer or an auditor might ask for. A certificate, for example. Then ask a colleague who's allowed to see it to find it, starting only from the asset. And look at the clock.

Now imagine that Maximo isn't there. What would they need? The asset number, the title, the path. You've just written the first three columns of your index.

### Close

**MARK:** The article is on the SCAITECHS website, with the building blocks, the request form and the way to decide what goes where.

And the certificate for the lift? The archive copy still knew which record owned each file. So the team built the index from there, added it to the search, and found it. The claims handler typed the asset number, and there it was.

Nineteen thousand files, and it was number eleven thousand and something. It usually is.

**NARRATION:** Thanks for watching. The claim, the lift and the files were invented. Check your licences with IBM, your options with MRI, and your retention periods with your own advisers.
