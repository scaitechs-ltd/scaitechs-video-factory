# Preparing Maximo Application Suite for a Penetration Test: Scope, Evidence and Fixes: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); TLS = "T L S". Read at about 150 words a minute.

Spoken words: 1290. Estimated runtime at 150 wpm: 8:36 plus a 20 s end card.

## Part 1: Hook (75 words, about 0.5 min)

### Hook

**NARRATION:** A penetration test finds sixty-two problems. Eight actions deal with them all. And the four most dangerous findings are almost at the bottom of the list.

**MARK:** I'm Mark, an AI-generated presenter. This is general information, not advice, and the sources are in the article.

Today: how to prepare Maximo Application Suite for a penetration test. What goes in the scope, whose permission you need, and how a long report becomes a short list of repairs.

## Part 2: What you're paying for (220 words, about 1.5 min)

### A thick report

**MARK:** In a penetration test, specialists try to get past the protection of a system, with your permission, and tell you how they did it. A good test shows you a gap you didn't know about.

A poor one gives you sixty pages from a scanner. It lists software libraries inside IBM's product that you can't change yourself. Meanwhile, nobody tried the custom screen, the copied administrator account, or the forgotten interface. But the report is thick, and it looks lovely on a shelf.

The National Cyber Security Centre in the United Kingdom sees a test as a way to gain confidence in your own process for finding and fixing weaknesses. It shouldn't be the main way to find them. So do the simple checks yourself, and pay the testers for the difficult part.

### Five layers

**MARK:** Where's the difficult part? Picture the suite as five layers.

At the top, your people and their access. Next, your own changes: scripts, screens and interfaces. Then IBM's product. Then OpenShift, the platform underneath. And at the bottom, the cloud and the network.

IBM maintains its product, and publishes security bulletins. But nobody else will test your scripts, your security groups and your interfaces for you. The two top layers are unique to you. Aim there first, and ask the testers to give every finding a layer.

## Part 3: Permission in writing (165 words, about 1.1 min)

### Who has to agree

**MARK:** Before anyone tests anything, get permission in writing. Testing a system without it can be a crime. In the United Kingdom, the law on unauthorised access is the Computer Misuse Act of 1990.

And your own signature may not be enough, because parts of the system belong to others. Microsoft publishes rules of engagement for Azure. Amazon has a testing policy. Red Hat has a request form for its managed clusters. The rules change, so read them on the day you plan.

If IBM runs the suite for you, get written approval first. The process for that is to confirm with IBM. And leave your partners' systems out, unless they agree in writing.

**CHALLENGER:** While they're at it, can they test the plant controllers too?

**MARK:** No. If Maximo receives data from machines, the test stops at the edge of that network. Something harmless for a web page can stop an old controller. That work needs its own specialists, and a competent person who decides about safety.

## Part 4: One page of scope (197 words, about 1.3 min)

### In, out, and agree first

**MARK:** Now write the scope, and make it fit on one page.

In scope: sign-in and user roles, custom scripts and screens, interfaces with test keys, attachments and reports.

Out of scope: partner systems, plant networks, overload tests, and real personal data.

And a third list: only with a signed decision. Anything in production. Anything outside office hours. And any trick played on your staff.

### Four good questions

**MARK:** Then give the testers goals. A goal works better than a list of addresses. Here are four.

Can one supplier's user see the work orders of another supplier? Can a technician approve their own purchase? Can somebody without an account read an attachment through its address? And can one leaked interface key read more than its interface needs?

A manager understands those questions, and a manager will care about the answers.

Create three or four test accounts, with different roles and an end date. If the testers see only the sign-in page, you've paid to test a door, and learned nothing about the rooms.

Use a separate environment, with the same version, the same configuration and safe test data. Write down where it differs from production. The test says nothing about those differences.

## Part 5: Do your homework (187 words, about 1.2 min)

### Before the testers arrive

**MARK:** The preparation starts early. In our plan, five weeks before, you agree the scope and ask for permission. Three weeks before, you install the latest updates, and run your own scan. Two weeks before, accounts, addresses and drawings are ready.

During the test, one contact answers the phone, and you talk every day.

In that homework week, look at one list above all: who has full control of the cluster. The article has commands that only read. The list is often longer than people expect. Some lines belong to the platform itself. For every person and every group, ask for the reason.

### Which mode do you really have?

**MARK:** One point is new in version nine point two. The suite has three permission modes. Minimal gives it no cluster-wide roles, with a few exceptions. The other two, namespaced and cluster, give it more.

**CHALLENGER:** Then we're fine. The default is minimal, isn't it?

**MARK:** Careful with the word "default". IBM's guide, as of December 2026, says the operator packages start in minimal. But the command-line installer offers cluster as its default. So check which mode you really have. Tell the testers, and write down the reason.

## Part 6: Sixty-two findings, eight actions (166 words, about 1.1 min)

### Count the causes

**MARK:** The report arrives. This example is invented. Sixty-two findings. Read one by one, that's a year of work, and a very quiet meeting.

So sort them by cause.

Thirty-five are old libraries in product images. One action: move to a newer catalog, which is IBM's dated list of versions. Twelve are weak TLS settings, the encryption on a web address, all on one entry point. One change.

Eight are accounts with too many rights. Two actions. Four are custom interface scripts that forget to check the user's rights. Four corrections. And three are false alarms. You record the reason.

Sixty-two findings. Eight actions.

### The biggest number isn't first

**MARK:** Which one do you do first? The bar with thirty-five looks frightening. But a library can carry a high score, and still not be reachable in your set-up.

The four scripts are different. Any user could reach other people's data. So they come first.

For every cause, ask three questions. Who can reach it? What could they get? And what already stops them?

## Part 7: IBM's part, and proof (173 words, about 1.2 min)

### Leave the image alone

**MARK:** For findings inside IBM's product, don't replace a library yourself. The next update brings the old one back, and support becomes difficult.

Look for the finding in IBM's security bulletins. Install the version with the fix, in test first. If there's no bulletin, open a support case, with the evidence. And until the fix arrives, reduce who can reach the weak part. Write that decision down, with an end date.

Another invented team did all of this. It updated, and closed thirty-five library findings. A year later, the next test showed forty-one. The team had updated once, for the test. Afterwards, nobody owned the update calendar. That calendar closes more findings than any single project.

### Closed means repeated

**MARK:** A finding is closed when somebody other than the fixer has repeated the check. So put the retest in the contract from the start. It's easy to forget, and hard to add later.

And protect the report. It's a map of your weak points. Store it like a password, and remove the test accounts on the last day.

## Part 8: Tomorrow morning (107 words, about 0.7 min)

### Action and close

**MARK:** Tomorrow morning, before you ask for a single quotation, take one page and write three things.

The four questions you want answered. Who owns each of the five layers. And whose permission you need.

Then run the read-only check on who controls the cluster. Fix what you find now, and the testers can spend their time on something harder.

The preparation pack in Excel, with the scope page, the permission list, and a sheet that groups findings by cause, is with the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. Don't count the findings. Count the causes, and start with the one that anybody can reach.
