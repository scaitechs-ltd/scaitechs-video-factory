# Maximo 7.6 to Maximo Application Suite 9.2: Twenty Problems to Meet on Paper First: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1545. Estimated runtime at 150 wpm: 10:18 plus a 20 s end card.

## Part 1 (136 words, about 0.9 min)

### Hook

**NARRATION:** Tuesday. The final rehearsal was perfect. Every number matched. There was cake.

Then a manager puts his head round the door. "It's only a small thing," he says. "Could we change the closing date in the filter? Just a little?"

It takes four minutes. Everybody's happy. And on the weekend of the real move, thousands of work orders aren't there.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The manager, the door and the cake are invented.

The article lists twenty problems that happen when you upgrade Maximo 7.6 to Maximo Application Suite 9.2. Each one has a cause and a fix. I won't read you all twenty. I'll show you the ones that hide best. And at the end, we'll go back to that door.

## Part 2 (98 words, about 0.7 min)

### Meet them on paper

**MARK:** The twenty problems come in four families. Data, code, platform and people.

And there's a very simple way to use them. On the first day of the project, take the ones that could happen to you, and put them into your list of risks. Then write one test for each of them, for your rehearsal.

**CHALLENGER:** It feels a bit gloomy, to start with a list of disasters.

**MARK:** It's the opposite. A problem on paper, at eleven in the morning, costs you ten minutes. The same problem at night costs you the night. And it always brings a friend.

## Part 3 (347 words, about 2.3 min)

### The data that changes quietly

**MARK:** Let's start with the data. There are seven of these, and most of them come from two places. The new database behaves differently from the old one, or an old fault was never cleaned up.

Here's one. After the move, somebody searches for a supplier, and finds nothing. The supplier's there. But the old database didn't care about capital letters, and the new one does. Nothing is broken. There's no error message. So you set that behaviour deliberately, and you test some searches.

Here's another. A job was finished at ten past midnight, on the first of the month. Now the system says that it was finished on the day before. The clocks of the two servers live in different time zones. One hour, and near midnight, it's another day. So fix the time zones, and convert the times once. Only once. If two people both correct it, you're wrong again, in the other direction.

And a small classic. One database thinks that an empty text is the same as nothing at all. That's ORACLE. Others don't agree. So decide on one rule, for the load and for the comparison.

### The loud ones

**MARK:** Other data problems are loud.

The upgrade of a large database can run for days, because nobody removed the old history, or because the server's too small. So measure it in the first rehearsal. Archive first, remove second, and give the database more power for the upgrade.

Or it stops in the middle, because of an old error in the structure, a pending change, or a custom trigger that's still switched on.

Or everything works, until Monday. Then somebody creates a new record, and the system says that the number already exists. The counter was behind the highest number that you'd loaded. So put it above that, as a step on the night.

There's even a very specific one. On DB2, one upgrade step can fail because a value is cut short. IBM has a technical note about it, and the number is in the article. So check IBM's notes for your exact versions, before every rehearsal.

## Part 4 (254 words, about 1.7 min)

### The code that nobody remembers

**MARK:** The second family is the code. Your custom Java was written for an older version of Java. Maximo Manage 9.2 runs on Java 25. So some custom classes won't even start. If you can, replace them with a script, or with configuration. Rebuild the rest, and test it again.

Then there's the one with no documents. The developer left years ago, and his name is only in a comment. You study the code, you look at the logs, and then you decide with the owner. Keep it, replace it, or let it go.

And the reports have a new engine. A report that fails is easy, because you can see it. The dangerous one is the report that runs, looks lovely, and shows a different total. So compare the totals, old and new, for every report.

### The silence of an interface

**CHALLENGER:** And the integrations? If one stops, we'll get an error, won't we?

**MARK:** You'd think so. But some of them just stop, without a word. The address changed, or a certificate, or the way that they sign in. And the first person to notice is somebody in finance, on Thursday. "It's been very quiet this week."

So send one test message through every single interface. And keep a list of all the certificates.

Files are similar. An old process writes to a folder on the server. In the new world, that folder doesn't exist. The application runs in containers, and they don't keep things for you. So those files need shared storage, and the attachments need their new address.

## Part 5 (166 words, about 1.1 min)

### The platform, and the people who run it

**MARK:** The third family is the platform. Mostly, it's about size and skills.

The upgrade can be slow, because the cluster is too small, or because it has to download everything first. Use IBM's guidance for the size, and fetch the software in advance.

If your system has no internet access, be careful with the supporting services. One of them may jump over a version that it isn't allowed to skip. MongoDB is the example in the article. So follow the order in the release notes.

And somebody has to run OpenShift. If your team has looked after Maximo and WebSphere for years, that's a new trade. Train them early. Or choose a service where somebody else does it. But decide. Don't discover it.

And then the costs. If the business case only counted licences, the rest will arrive later, and it'll be a surprise. The platform, the skills, and the months when both systems are running. So calculate the whole cost, over three to five years.

## Part 6 (295 words, about 2.0 min)

### Nobody's job

**MARK:** The last family is people. Four problems, and they all begin with a decision that came too late.

Users see the new screens for the first time on the first day, and they don't like them. Of course they don't. So show them early, and find one person on each site who's curious, and who can help the others.

Then there's the one that nobody owns. The client thinks that the integrator's doing it. The integrator thinks that it's the host. The host has never heard of it. So put one name next to every object, and every interface.

### The box that wasn't archived

**MARK:** And there's one that you can't repair.

Somebody removes the old data from the source, to make the upgrade faster. It's a good idea. But nobody checked the archive. And three months later, somebody needs a record from years ago, and it isn't in the archive, and it isn't in the new system. It isn't anywhere.

So the order never changes. Archive. Check that everything's there. Then remove. Then upgrade.

**CHALLENGER:** We have a backup. Doesn't that cover us?

**MARK:** It isn't the same as a proven archive. The article's rule is very short. If the archive isn't proven, don't delete anything.

### Back to the door

**MARK:** And now, the manager. He wasn't careless. It was a reasonable request. The problem was the day.

The rehearsal had proved the old rule. The new rule had never been rehearsed by anybody. So what they ran on the big weekend was, really, a first attempt.

Afterwards, that team agreed on one line for the next plan. After the freeze, any change to a rule costs one more rehearsal.

**CHALLENGER:** So the answer is no?

**MARK:** It isn't a no. It's a price. And it's amazing how many urgent little changes can wait, once they have a price.

## Part 7 (249 words, about 1.7 min)

### If you only remember a few

**MARK:** The article ends with ten lessons. Let me give you the ones that I'd write on the wall.

It's a new platform, and not a patch. Upgrade a copy of production in the first month, even if it's ugly. Make your list of custom code from the database, and not from the documents. Rehearse three times, and compare the results every time. If you want to change the database engine, do it as a separate project. And keep the old system, so that people can read it but not change it, until the archive is signed.

### Three lines this week

**MARK:** This week, open the article, and choose three of the twenty. Only three. The ones that made you a little uncomfortable.

For each one, write down two things. How would we notice it? And who would notice it first?

If the answer to the second question is "the customer", put that one at the top.

### Close

**MARK:** The article is on the SCAITECHS website, with all twenty problems, their causes and their fixes.

And on the next project, it's Tuesday again. The rehearsal was perfect. There's cake. A manager puts his head round the door. "It's only a small thing."

And somebody smiles, and says, "Of course. That's one more rehearsal. Which day suits you?"

He thinks about it. Then he takes a piece of cake, and goes.

**NARRATION:** Thanks for watching. The manager and his small thing were invented. Check IBM's technical notes for your exact versions, and test on a copy before every rehearsal.
