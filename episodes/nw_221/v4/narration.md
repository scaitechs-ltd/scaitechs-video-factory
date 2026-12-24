# Emails From Maximo That People Read: Templates, Listeners and Fewer Alerts: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1487. Estimated runtime at 150 wpm: 9:55 plus a 20 s end card.

## Part 1 (114 words, about 0.8 min)
### Hook

**NARRATION:** A pump fails in the night. Maximo sends the alert, on time, to exactly the right person.

In the morning it's still unread. It's sitting in a folder called "Maximo", with two thousand others.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

So, who failed? Not the system. And I'd say, not the person either. Week after week, that person learned that emails from Maximo can wait.

Let's undo that lesson. We'll decide which messages deserve to exist, write one that gets an answer, open a mailbox without starting a flood, and look at a change at Microsoft that could make everything go quiet.

## Part 2 (176 words, about 1.2 min)
### Who's sending all this?

**MEI:** The words of a message live in a communication template: the text, the subject, the recipients. But a template is like a letter in a drawer. Somebody has to post it.

There are four possible postmen. An escalation sends it when a time or a condition is reached. A workflow sends it when work arrives at a step. A person can send it from a record. And a script sends it when the code decides.

Why does that matter? Because one day someone says, "please stop this email". If you simply switch off the template, you may also silence another process that needed it. So first find the postman.

One more habit to know. An escalation normally works record by record. Twenty overdue work orders give you twenty emails. Not one email with twenty lines. If people need a list, give them a list: a scheduled report, or a view on their home page.

Everything here applies to Maximo seven point six, and to Manage in Maximo Application Suite nine. Check the details on your release.

## Part 3 (250 words, about 1.7 min)
### Three questions, one no

**MEI:** Now take any message and ask three questions.

Does it ask one person to do something? Does it matter today? And would that person miss it in the place where they normally work?

One no is enough. Don't send it.

An approval that blocks a team: send it. Overdue work that somebody must look at this week: put it in a list. A copy to a manager, "for information"? Be brave.

### From six hundred to sixty-four

**MEI:** Let's try it on an invented site with four supervisors. It sends six hundred emails a week.

Three hundred announce that a status has changed. Nobody acts on them. Stop.

A hundred and forty are daily reminders about overdue work. They become one weekly list for each supervisor. That's four.

A hundred and twenty announce a new assignment. Keep only the emergencies. That's twenty.

And forty ask for an approval. Those stay, with a better subject.

Six hundred has become sixty-four. At thirty seconds each, five hours of opening and closing have turned into thirty-two minutes.

But time isn't the real prize. Before, only one message in fifteen was an approval. Now it's more than half. When the phone buzzes, there's a good chance it means something.

**CHALLENGER:** And when somebody complains that their favourite email has disappeared?

**MEI:** Tell them before it happens. Which message stops, on what date, and where the information lives now. Take the template out of the escalation or workflow, then keep it for a month. If nobody asks, retire it. Usually, the silence is deafening.

## Part 4 (192 words, about 1.3 min)
### The subject is the message

**MEI:** Many people read only the subject, on a phone, probably while walking. So that's where the message goes.

"Work order notification" says nothing. Try this instead. "Approve by two o'clock: work order ten forty-two, pump P seven." The action, the time, the thing. You could answer that in a lift.

Then keep the body to three short lines. What to do. Where it is. Why now. Add a link to the record. And send it from a team that answers, not from an address that begins with "no reply".

Maximo fills in the real values for you. You write a colon and the name of a field, and the message shows what's in the record.

Test it with a real record, though. Is the location empty? Then your beautiful sentence has a hole in it. Did the record number arrive with a thousands separator? That can break the link. Is the reader a supplier, who may not be able to open an internal link at all?

And one thing that isn't about style. An email leaves the control of Maximo. So keep health details, private addresses and access codes out of it.

## Part 5 (224 words, about 1.5 min)
### One holiday, a hundred and sixty-eight tickets

**MEI:** So far we've been sending. Maximo can also receive. An email listener reads a mailbox and turns each message into a record, such as a service request. It's kind to people who don't use Maximo. It's also a door that opens onto the street.

Here's the classic accident, with invented numbers.

It's six in the evening. Someone writes to the mailbox and goes on holiday. Maximo answers politely, "we've received your request". The holiday mailbox answers politely, "I'm away until the fifteenth". Maximo sees a new email, and makes a new ticket. And answers it.

Two very polite machines. All night long.

The listener looks every five minutes, so that's twelve tickets an hour. By eight in the morning, there are a hundred and sixty-eight.

How do you stop it? Drop automatic replies at the mail server, before the listener sees them. A standard from two thousand and four, R F C three eight three four, describes a header that marks automatic messages. Not every mail system uses it well, so don't rely on it alone. Add an alert, for when one address creates too many tickets in an hour.

Give the listener a mailbox of its own. Block dangerous attachments before Maximo reads them. Decide what happens when the sender is unknown. And give one named person the list of messages that failed.

## Part 6 (336 words, about 2.2 min)
### When everything goes quiet

**MEI:** The opposite problem is silence. If your mail is in Microsoft three sixty-five, please listen to this part twice.

For years, many systems have sent email with a simple user name and password. Microsoft calls that Basic authentication, and it's retiring it for sending through Exchange Online. The name to look for is S M T P auth.

This is the position on the twenty-fourth of December, twenty twenty-six. In its timeline of January twenty twenty-six, Microsoft said that existing customers would have it switched off by default at the end of December twenty twenty-six. An administrator can switch it on again. New customers, created after that, won't have it by default. And the date of the final removal? Microsoft plans to announce it in the second half of twenty twenty-seven.

There's a newer reminder, from the sixteenth of December. Press reports say the change will start in late January twenty twenty-seven, and reach customers gradually. We haven't confirmed that, and it may be wrong. These dates have moved before. So ask your Microsoft three sixty-five administrator to read the message centre of your own tenant. Not this video. Not a news site.

**CHALLENGER:** If we can switch it back on, where's the hurry?

**MEI:** That switch buys you time. It doesn't buy you a solution. Plan the move to OAuth, where the system signs in with a token instead of a password, or to another mail route that your organisation approves.

And notice that sending and receiving are two separate settings. IBM has support pages about OAuth for the listener. For sending, its public notes for Manage nine point two point zero list support for OAuth too. Ask IBM which release and which fix you need for each one, above all on seven point six point one.

If you run the suite, there's one extra trap. The suite has mail settings of its own, for its own emails. Whether Manage can share them for your workflows and escalations is something to confirm with IBM for your release.

## Part 7 (195 words, about 1.3 min)
### Tomorrow morning

**MEI:** Tomorrow morning, ask your mail team one question. How many emails did the Maximo address send last week?

Ask them, rather than Maximo. Its own communication log may not hold every message, for example those from workflows or escalations. The article has a query for the log, so you can compare the two.

Then take the biggest group and ask: who did something because of this? If the room goes quiet, you've found the first alert to stop.

While you're there, list every address that sends or receives for Maximo, and ask how each one signs in. Test one message from an escalation, one from a workflow, and one into the listener. And set an alert for silence. A mailbox that has stopped doesn't send you an email about it.

### Close

**MEI:** One day the pump will fail again. I'd like that message to arrive in a mailbox where people still believe you.

The template, the checklist and both Microsoft posts are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The examples were invented, and the sources were checked on the twenty-fourth of December 2026. The Microsoft dates can change, so check your own tenant.
