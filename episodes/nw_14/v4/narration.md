# Users and Sign-In in Maximo Application Suite 9.2: What Was Removed: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SAML = "sam ull"; LDAP = "ell dap"; API = "A P I"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1394. Estimated runtime at 150 wpm: 9:18 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** When a script for new starters breaks, the new person complains by ten past nine.

When a script for leavers breaks, nobody says a word. Leavers never call the service desk.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

Maximo Application Suite nine point two changes where users live, and it removes some of the machinery around them. You'll learn what IBM confirms, what's only reported, and how to find the scripts that will stop working, before the upgrade finds them for you.

## Part 2 (272 words, about 1.8 min)

### One home instead of two

**MARK:** Until version nine point one, every person existed twice. The core of the suite kept a user record in MongoDB, a document database. Maximo Manage kept another one in its own relational database. And background programs copied people between the two.

In which direction? That changed. Before nine point one, mainly from the suite to Manage. In nine point one, mainly from Manage to the suite, with some changes still going the other way.

You can guess the problem. Copies drift apart. Somebody could sign in to the suite, and Manage had never heard of them.

In nine point two, users have one home: the Manage database. IBM's Real Estate and Facilities application is a special case, so if you use it, confirm the details with IBM.

That's a good change. But anything you built around the old copy may be standing on air.

### What IBM confirms

**MARK:** So let's be careful about who says what. IBM publishes short technical release notes with its catalog of software versions. Those notes confirm four things.

The programs that copied users and groups into Manage are removed.

Synchronisation with a company directory still exists, but it now writes to Manage, by a new route.

MongoDB no longer checks the user when they sign in.

And the old user collections in MongoDB are set aside. They're renamed, and a backup is made. So a script that still reads the old ones finds nothing there.

The notes also say that some user APIs that weren't used have been removed. An API is an address where one program asks another to do something. In this case, to create a user, for example.

## Part 3 (235 words, about 1.6 min)

### What's only reported

**CHALLENGER:** Which addresses, exactly?

**MARK:** That's the right question, and the release notes don't give a list.

Several independent sources report the same three groups. Creating users. Assigning them to a workspace. And assigning fixed roles. All three were deprecated in nine point one, which means: still there, but please stop using them. In nine point two, they're reported as gone.

IBM's own open source library gives a strong hint. Before nine point one, it created users through the suite. From nine point one, it goes to Manage instead. That shows what IBM's tool does. It isn't an official list, so ask IBM for the list that fits your exact version.

And be careful with the new route. In a community discussion, one user reports that importing an incomplete export deleted a user. Test every change on a copy.

### Local passwords

**MARK:** Then there are local passwords. Those are passwords that the suite checks itself, without a company directory.

Partners report that the upgrade moves them to the Manage database. But one consultancy describes a case where that job failed. With the workaround, local passwords don't move.

People who sign in through LDAP, SAML or OAuth aren't affected.

So plan for both results. List everybody with a local password. Test one of them in every rehearsal. And have a tested way to reset them. That list includes your emergency administrator. You don't want to discover that one during an emergency.

## Part 4 (94 words, about 0.6 min)

### What stays

**MARK:** Now breathe out, because a lot stays.

SAML sign-in stays. Directory synchronisation stays. API keys for integrations stay, and they belong to Manage users. MongoDB stays too. Only its role for users has changed, so please keep its backup.

There's one line in the notes that deserves attention. Version nine point two point nine mentions a script that restores user properties in Manage after a bad upgrade from nine point one. The notes don't say more. Ask IBM whether your upgrade path is affected, and compare the user records before and after each rehearsal.

## Part 5 (172 words, about 1.1 min)

### Where callers hide

**MARK:** Which brings us to your scripts. Who calls the old user APIs? Usually it's something nobody thinks of as an integration.

Look in four places. The scripts for joiners and leavers, often run by the service desk. Self-service portals, for contractors, say. Test tools that create users for every run. And identity products with a custom connector.

Collect those scripts and settings in one folder, and scan them for the old addresses. We've made a small tool that does it. It lists each suspicious line, and masks the secrets it recognises. It can't recognise all of them, so treat the result as sensitive.

If you're still on Maximo seven point six, check the scheduled tasks as well. If the old directory task is active, a directory may be feeding your users today. The suite has its own way to do that, so the feed needs a new design.

You don't have to wait for perfect certainty from IBM. Find your callers now, and IBM's answer will have a short list to check.

## Part 6 (192 words, about 1.3 min)

### What replaces them?

**MARK:** For each caller, choose a replacement.

For many joiners and leavers, use directory synchronisation, and watch how the groups are mapped. For portals and special cases, use the supported user API of your release. And for a few users each month, do it by hand, with a clear request and a check.

**CHALLENGER:** Couldn't I just write the user into the table with S Q L?

**MARK:** You could, and you'd regret it. It skips the rules of the application, and it leaves no trace in the electronic audit. It's the one method that breaks things and hides the evidence.

### Is a new script worth it?

**MARK:** Before you rewrite a script, do a small sum. This case is invented.

A service desk creates forty users a month. By hand, each one takes six minutes. That's four hours a month.

A new script takes three days, with tests. Call it twenty-four hours. So it pays for itself in six months. Good, write it.

Now take ten users a month. By hand, that's one hour. The same script needs two years to pay back. Perhaps what you need there is a good form and a checklist. Less exciting, and finished by Thursday.

## Part 7 (161 words, about 1.1 min)

### The leaver who stayed

**MARK:** Back to those silent leavers. In another invented example, the leaver script failed after the upgrade. It wrote an error into a log, and nobody read the log. For five weeks, no leaver was removed.

The team had tested the script. They'd tested it for joiners.

Now their plan includes a leaver, every time. And they get an alert if the script removes nobody for two weeks. Silence has become a signal.

### Five checks

**MARK:** So after every rehearsal, make five checks.

Count the users by status, before and after. Compare the members of each group. Sign in with a directory user, a local user and the emergency account. Create, change and disable one test user. And run every script that manages users. Then open its log, and actually read it.

A difference isn't always an error. If you come from nine point one, some people may have existed only in the core of the suite. But every difference needs an explanation before go-live.

## Part 8 (175 words, about 1.2 min)

### Tomorrow morning

**MARK:** Tomorrow morning, ask the service desk one question. When somebody joins or leaves, what do you run?

Whatever they show you goes into the folder. Then send IBM three questions. Which user APIs are removed in our exact version, and what replaces each one? Do local passwords move on our upgrade path, even after a failed job? And does the repair script in the nine point two point nine notes concern us?

If you're on nine point one, start now. Practitioners describe the old addresses as deprecated there, not removed. So you may be able to test the new way beside the old one.

### Close

**MARK:** One home for every user is a better design. Just make sure that the people who've left don't still have a key to it.

The scanning tool and the full list of questions are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The examples were invented and the sources were checked in December 2026. Some points are reported by practitioners, not confirmed, so check your exact version with IBM.
