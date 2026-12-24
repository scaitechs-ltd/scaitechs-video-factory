# Domains and Conditional Security in Maximo: Show Each Person Only What Fits: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1491. Estimated runtime at 150 wpm: 9:56 plus a 20 s end card.

## Part 1 (110 words, about 0.7 min)
### Hook

**NARRATION:** A supplier must not see what a job costs. So somebody opens the work order screen, hides the field, and closes the request. Two minutes. Lovely.

Six months later, the same supplier opens a different application. And there's the cost.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

Nothing broke in that story. The rule did exactly what it was told. It guarded one screen, and the data had other doors. So today you'll get one question that tells you where each rule belongs, and a small test with four users that catches the usual mistakes before a supplier does.

## Part 2 (227 words, about 1.5 min)
### Four places for a rule

**MARK:** In Maximo, a rule about who sees what can live in four places.

It can sit on a value in a list. The list behind a field is called a domain. Work type is one. You can offer a value only when it makes sense.

It can sit on the data itself. That's a data restriction, and it works on the business object, underneath the screens.

It can sit on an action, such as Approve, in one application.

Or it can sit on a screen control. That changes how one field looks, on one screen. Nowhere else.

All four can use the same tool, a condition. A condition is a stored rule that's either true or false. You write it once, in the Conditional Expression Manager, and you can use it in any of the four.

You'll find these tools in Maximo seven point six, and in Manage, inside Maximo Application Suite nine. The menu names can differ, so check yours.

### The one question

**MARK:** So how do you choose? Ask this. Would it be a problem if this person saw the value somewhere else?

If yes, you need protection. Use a data restriction.

If no, if it's only confusing, you need comfort. A condition on the list or on the screen will do.

Protection, or comfort. Most of the trouble starts when somebody orders the first, and gets the second.

## Part 3 (193 words, about 1.3 min)
### Shorter lists, better data

**MARK:** Let's start with comfort, because it's underrated.

People pick the first value that looks about right. It isn't laziness. They have a job to finish. So take away the values that can never be right.

Here's an invented list of reasons, with thirty-six values. Six are for everybody. Twelve are for technicians, ten for planners, eight for stores.

Without conditions, everyone scrolls through thirty-six. With them, a technician sees eighteen, a planner sixteen, and a storekeeper fourteen. Nobody needed training.

You add the condition to the value in the Domains application. It can ask about the record: is this an emergency job? Or about the person: is this user in the planners group?

Three warnings.

It works for the future. Old records keep the value they have, so your searches and reports still need it.

One domain can serve several objects. If your condition names a field that one of them doesn't have, it fails. IBM has a support page about that very error.

And values for one site can replace the general ones, so people there may stop seeing the rest. Confirm that on your release, and test it in two sites.

## Part 4 (180 words, about 1.2 min)
### Now protect something

**MARK:** Now protection. A data restriction belongs to a security group. Or to everybody, if you make it global.

It can do four things. Hide a field, or a whole object. Make it read-only. Make a field required. Or the strong one, called qualified: the group reaches only the records that meet a condition.

A qualified restriction adds your condition to the group's own queries. So it runs with every search they make. If it filters on a column without an index, every list gets slower for those people. They won't say "your condition lacks an index". They'll say "Maximo is slow today".

There's a second surprise. Normally in Maximo, joining another group gives you more. A restriction can take something away. So a promotion can come with less access. Test it before the congratulations.

**CHALLENGER:** So with a data restriction in place, the cost is finally safe?

**MARK:** Safer. A report that reads the database directly doesn't pass through the business objects. Don't assume it obeys. If a restricted group can open a report, test that report, with one of their users.

## Part 5 (232 words, about 1.5 min)
### One person, two groups

**MARK:** Here's the test that most teams forget. The figures are invented.

A site has twelve hundred open work orders. Supplier A has three hundred. Supplier B has a hundred and eighty. The site's own team has the other seven hundred and twenty. Each supplier has a group, and each group sees only its own work.

Now meet the coordinator. This person looks after both suppliers, so they belong to both groups. What do they see?

They need four hundred and eighty. Three hundred, plus a hundred and eighty.

But suppose the system insists that both rules are true at once. No work order belongs to two suppliers. So the list is empty. An empty screen on the first day in a new role, and a call to the help desk.

And if a rule is missing, they see all twelve hundred. That one is worse, because nobody calls about it.

**CHALLENGER:** So which one does Maximo do?

**MARK:** I'm not going to guess, and please don't either. How several restrictions combine on one object is a detail to confirm with IBM for your release. There's an IBM support page that clarifies it, and the link is in the article. Or create one test user and look. It takes ten minutes.

If the answer isn't four hundred and eighty, don't fight it. Make one group for the coordinator, with one condition that covers both suppliers.

## Part 6 (233 words, about 1.6 min)
### Be the user

**MARK:** Now test it properly. And here's the catch: you, the administrator, are the worst possible tester. You usually see everything.

So create users who belong only to the groups in question. For our example, that's four. One in group A. One in group B. One in both. And a planner with no restriction, who should see all twelve hundred.

Then follow a simple order. Write the rule in one sentence. Decide: protection or comfort? Calculate the number you expect, before you look. Build it in a test system. Sign in as each person, and compare.

And then comes the step that people skip. Try the other doors.

Open other applications that show the same records. Download a list. Run every report the group can run. Call the programming interface with that user's key. Look at the mobile app, after a fresh sync.

In our article there's a case, also invented, where the cost had been hidden on the main screen. The supplier found it in a list downloaded from another application. The team replaced the screen rule with a restriction on the field. Then it went round every door again, and the reports that read the database directly needed a fix of their own.

There's a free Excel sheet for this, with a row for each user and each door. You type what you expected and what you got. It marks the difference.

## Part 7 (168 words, about 1.1 min)
### Find what you already have

**MARK:** Your system probably has some of these rules already. Somebody added them, for a very good reason, in a very bad week.

The article has three queries that only read data. One lists the restrictions, with the group that owns each. One shows the objects where several groups have a qualified restriction. That's your test list, because each of those needs a user who sits in two groups. And one counts the list values that carry a condition. Confirm the table names on your release, and run them on a copy.

If the group name is empty, look at that row first. It can mean a global restriction, one that touches everybody.

Then tidy up. Keep the number of conditions small, because each one is a rule that somebody has to explain in five years. Name it after its purpose. "Supplier own work" tells a story. "Condition one thousand and twenty-three" tells you nothing, and it'll be your phone that rings. Put the business owner in the description.

## Part 8 (148 words, about 1.0 min)
### Tomorrow morning

**MARK:** Tomorrow morning, choose one rule. The one that worries you most. It's usually a cost, or a supplier.

Write it in one sentence. Calculate the number of records that person should see. Then sign in as a test user with exactly their groups, and count.

If the number is right, try one more door. If it's wrong, that's a good morning's work. You found it before they did.

**CHALLENGER:** And if hiding the field on the screen is really all we need?

**MARK:** Then hide it, with a clear conscience. Just write "comfort" next to it, so nobody mistakes it for a lock.

### Close

**MARK:** The queries, the test sheet and the links to IBM's pages are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The examples and figures were invented, and the sources were checked in December 2026. Test every rule on your own release before you trust it.
