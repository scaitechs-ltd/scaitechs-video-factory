# One Hundred Errors, Five Tickets: MRI Evolution Data Quality in Azure DevOps: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL SERVER read as words ("sequel server"); MRI = "M R I"; FSI = "F S I"; ICO = "I C O"; CSV = "C S V"; VAT = "V A T"; HR = "H R"; NHS = "N H S". Read at about 150 words a minute.

Spoken words: 1384. Estimated runtime at 150 wpm: 9:14 plus a 20 s end card.

## Part 1 (96 words, about 0.6 min)

### Hook

**NARRATION:** Take one hundred wrong records and a weekly check. Raise a ticket for each record, every week, and after four weeks you have four hundred tickets. And still the same one hundred wrong records.

Group them differently, and you have five.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn how to turn a long list of errors into a few tickets that people will open, how to stop duplicates, and how to try it with a script that writes nothing until you allow it.

## Part 2 (173 words, about 1.2 min)

### What a ticket is for

**MEI:** The data here comes from MRI Evolution, a facilities management system. The tickets go to Azure DevOps, Microsoft's tool for planning and tracking work.

A check finds assets with no location, schedules that point to retired assets, and suppliers with no finance ID. The list is correct. It's also completely exhausting.

So ask what each problem needs.

Sometimes it's a few records, and somebody knows the answer and may change them. Correct them now. No ticket. The next check will confirm it.

Sometimes the record looks wrong, but it's right. The owner accepts it, with a reason and a date to look again.

And sometimes many records share one cause, and somebody has to decide something. That deserves a ticket.

Because a ticket is about the cause. Forty-two assets without a location is a symptom. The mobile form doesn't ask for a location: that's a cause. Correct it, and you prevent the next forty-two.

So here's the rule. One ticket for each combination of rule and owner, with the list of records inside.

## Part 3 (321 words, about 2.1 min)

### Getting the list out

**MEI:** First you need the failing records, and you need them safely. Don't run heavy checks on the live system in working hours.

MRI's public listing says that grids export to CSV or Excel. If your agreement includes a reporting copy, use that. During a migration, use your staging database, the workspace between the two systems.

Ask MRI which access your release and hosting allow. In December 2026 we found no public table structure, so the names in the article's query are invented.

Every rule returns the same six things. The rule's number, its text, how serious it is, the owner team, the record, and the wrong value.

Look at what isn't there. No caller's name. No phone number. No access code. No free-text note.

Many people can read a board, and tickets live for years. A record key is enough to find the problem.

**CHALLENGER:** What about the exceptions we've accepted? Won't they come back every week?

**MEI:** The query leaves them out until their review date. After that, they return. That's deliberate. An exception with no end date is just an error with good manners.

### A fingerprint

**MEI:** Now the clever part, which is really quite simple. How does the script know that a ticket already exists?

It takes the rule and the owner, and turns them into a short code. The article calls it a fingerprint. The script writes it on the ticket as a tag.

Same rule, same owner, same fingerprint. Every time. The count can change. The wording can change. The fingerprint doesn't.

On each run, the script groups the records, makes the fingerprints, and searches for an open ticket with that tag. If it finds one, it updates the count and adds a comment. If it doesn't, it creates one.

If a ticket was closed and the problem returns, you get a new one. That's useful. A rule that keeps coming back is telling you that the last solution wasn't one.

## Part 4 (225 words, about 1.5 min)

### The first run

**MEI:** Let's run it. The example is invented, and so are the hundred records in it.

The script reads the file, prints a plan, and calls nothing. That's the default. It has to be told to send.

The plan has five lines. North estates has forty-two assets with no location. South estates has eighteen, under the same rule. Different owner, so a different ticket.

Planning has twenty-five records. Procurement has nine. And North estates has six more, under another rule.

Forty-two, eighteen, twenty-five, nine and six. One hundred records. Five tickets.

You can read that plan in ten seconds, and argue about it before anything reaches a board.

### One week later

**MEI:** The same example, one week later. The total has fallen from one hundred to fifty-six. Good news, but don't stop at the total.

North estates went from forty-two to twelve. Somebody is working. Let them.

Planning went from twenty-five to twenty. Slower, but moving.

Procurement went from nine to zero. We'll come back to that zero.

The six are still six. They're minor, so plan them.

And South estates had eighteen, and still has eighteen. That's the most useful line on the page.

Nothing moved in a week. Perhaps the team is busy. Perhaps the instruction is unclear. Or perhaps they've been wondering, politely, why they receive tickets for somebody else's buildings. Ask whether the owner is right.

## Part 5 (264 words, about 1.8 min)

### Be careful with zero

**MEI:** Now, that zero.

**CHALLENGER:** Nine to nothing. Surely the script can close that one by itself?

**MEI:** It doesn't, on purpose. There are two ways to get no failures. The data is right. Or the check didn't run.

From the outside, they look exactly the same. So record every run, with the count for each rule. Then a person looks, sees that the check really ran, and closes the ticket with proof.

An empty file is not a success. It's an empty file.

### Connecting safely

**MEI:** A few words on the connection. The script uses three documented calls: search, create and update. Creating and updating were tested against a small imitation of the service, not a live organisation. So begin with a test project.

It has a brake. If one run would touch more than twenty tickets, it stops. A broken rule can fail on every record you own, and nobody wants to meet that on a Monday.

And it never writes to MRI Evolution.

Check the type of ticket too. The script creates an Issue. That type exists in the Basic and Agile processes in Azure DevOps, and Scrum projects use others. You can change it when you run the script.

Then signing in. Microsoft's guidance prefers Entra tokens, or an identity made for the service, to personal access tokens. If you do use a personal token, give it the scope for work items only, one organisation, and a short life.

One date for the diary. Microsoft's DevOps blog says that global tokens, the ones that work for all organisations, stop working on the twenty-seventh of January 2027.

## Part 6 (134 words, about 0.9 min)

### The Friday habit

**MEI:** The mistake I'd most like you to avoid looks like hard work. Here's an invented story.

A team corrects about forty asset locations every Friday. They're careful. They're reliable. They do it for three months, and the ticket never closes.

New assets keep arriving from a form with no field for the location. The team is mopping the floor, very well, with the tap still running.

So the ticket was linked to a change of the form. Two runs later, the rule showed zero.

**CHALLENGER:** Shouldn't we load all our rules now, and get the full picture?

**MEI:** You'd get the full picture, and nobody would look at it. Start with three rules, and choose rules that an owner has signed. If nobody will put their name to a rule, nobody will act on its ticket.

## Part 7 (171 words, about 1.1 min)

### Tomorrow morning

**MEI:** So, tomorrow morning. Open your last list of data errors. Don't correct anything yet. Group it by rule, and then by owner.

Count the groups. That's the number of tickets you need. It's probably much smaller than you feared.

If some records have no owner, that's your first finding. Give every site one owner team.

Then download the script and the sample file from the article, and run it without sending. For one week, only read the plan. After that, use a test project, and then the real board.

Run it weekly, just before the team meets. And set an alert for the day when the check itself doesn't run.

### Close

**MEI:** A good ticket doesn't say, here are your mistakes. It says, here's one cause, here's who can change it, and here's how we'll know.

The article on the SCAITECHS website has the script, the sample data and the query.

**NARRATION:** Thanks for watching. Agree the data route with MRI for your own release, and test the script outside your real board first.
