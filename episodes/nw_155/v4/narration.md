# Single Sign-On for Maximo Application Suite 9.2 With Microsoft Entra ID: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1582. Estimated runtime at 150 wpm: 10:33 plus a 20 s end card.

## Part 1 (133 words, about 0.9 min)

### Hook

**NARRATION:** It's five to eight on a Monday morning. Two hundred people type the right password. And all two hundred stay outside.

The servers are running. The database is fine. Nobody has been hacked. In a drawer, or more precisely in nobody's calendar, a certificate reached its last day on Sunday night.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. That Monday, its two hundred people and the drawer are invented.

Single sign-on is a small piece of configuration. It's also one of the very few that can lock everybody out at once. So let's plan it properly for Maximo Application Suite 9.2 with Microsoft Entra ID. For the people, for the interfaces, and for the day when the sign-in service itself isn't there.

## Part 2 (252 words, about 1.7 min)

### Four doors, one key

**MARK:** Single sign-on means that you have one company account, and you use it for every application. It feels like one door. In fact, there are four stops behind it.

First, there's you, with your company account. Then Microsoft Entra ID checks who you are. That's all it does. It says, "Yes, this is really her."

Then the suite looks for its own user, and for the AppPoints, which are the licence units. And finally, Maximo Manage looks at the security groups, and decides what you can actually do.

Why does this matter? Because when somebody says "I can't get in", there are four possible answers, and they often belong to different teams.

So the first decision is about owners. Who owns the application registration in Microsoft Entra ID? And who is allowed to change it? Write down the names.

The second is the route. SAML 2.0 is the common one with Microsoft Entra ID. But check which options your exact release of the suite supports, and ask your identity team which one they prefer. Do that before you commit, not after.

And the third is our friend from the drawer. The signing certificate has an expiry date. Record it, and put a reminder in the operations calendar.

**CHALLENGER:** The person who set it up will remember it.

**MARK:** I'm sure they will. Probably from their next job. Put it in a shared calendar.

If the certificate is renewed in time, nobody notices. Nobody sends you a cake, either. That's what success looks like here.

## Part 3 (257 words, about 1.7 min)

### Who creates the user?

**MARK:** Now, the people. Somebody new starts on Monday. Where does their user record come from?

There are three ways. It can be created at the first sign-in. It can arrive by synchronisation from a directory. Or an administrator can create it by hand. Each one behaves differently when people join, and when they leave. So choose one before you build.

Then comes a question that sounds boring, and isn't. How does the system recognise a person? What's the one thing that says, "This is the same human being as yesterday"?

**CHALLENGER:** The email address. Everybody has one.

**MARK:** Everybody has one, and it changes. People get married. People move to another business unit. On the day that the address changes, you may have a second user, with a clean history and very confused colleagues. Choose an identifier that never changes, and you avoid that.

### The old names still matter

**MARK:** If you're coming from Maximo 7.6, there's one more job. Map the old user IDs before the migration.

The old work orders refer to them. So do the labour records, and the audit trails. In three years, somebody will ask who approved that job, and the answer must still make sense.

### And when somebody leaves?

**MARK:** You disable the person in Microsoft Entra ID, and new sign-ins stop. Good. But don't close the ticket yet.

What happens to a session that's still open? What happens to the suite user? To the AppPoints? And to the jobs that are still assigned to that person?

Check all four. A person who has left shouldn't still be holding a licence, or a pump.

## Part 4 (324 words, about 2.2 min)

### One place decides the groups

**MARK:** So we know who the person is. Now, what can they do?

You've got two good choices. Groups in Microsoft Entra ID can drive the security groups in Maximo. Or the groups can stay inside Maximo Manage, and be managed there.

Both work. What doesn't work is a bit of both, without a rule. Then one list says yes, the other says no, and on a bad day, nobody knows which one is right.

So decide which system controls the membership, and write that rule down. One sentence is enough.

And before you move the old groups, look at them. Groups from Maximo 7.6 have often grown for years, and their rights overlap. If you move them as they are, you've built a beautiful new entrance to the same old maze.

Then agree how AppPoints are assigned. Licensing now sits at suite level, so it belongs in this conversation, and not in a separate one that happens in March.

### Interfaces don't have fingers

**MARK:** Now for the users that aren't people.

Single sign-on is for humans. An interface can't look at a sign-in screen, and it can't pick up a phone. So a script or an interface shouldn't depend on one.

Make a list of every system account that signs in today. The interfaces. The scheduled extracts. The reporting tools. The scripts that somebody wrote one Friday.

Many of them use a normal user name and a password. Sometimes several interfaces share the same account. And often, that account has very broad rights, because it was easier at the time.

Change three things. Replace the password with an API key. Give every integration its own key, and its own Maximo user. And give it only the rights that it needs.

**CHALLENGER:** One shared key would be much less work.

**MARK:** Until the day when you have to cancel it. With one shared key, you stop everything, including payroll's favourite report. With separate keys, you revoke one, and the others never notice.

## Part 5 (236 words, about 1.6 min)

### The day that the front door is closed

**MARK:** Now let's imagine that Microsoft Entra ID isn't available. It doesn't matter why. Can anybody still get in?

Keep at least one local administrator account that doesn't depend on it. People call this a break-glass account, like the little hammer on a train. You hope never to touch it, but you want to know where it is.

Store it securely. Test it on a schedule. And write down two things. The steps to sign in when the identity provider is away, and who is allowed to take them.

**CHALLENGER:** We have one. It's in the documentation.

**MARK:** And where's the documentation? If you need to sign in to read it, you've locked the hammer inside the box.

### Test with cold hands

**MARK:** Then go and test with the people who aren't sitting in the office.

Test on the mobile applications that the technicians really use, and on the devices that they really carry. Not on the new phone of the project manager.

Look at the conditional access rules in Microsoft Entra ID. They can ask whether a device follows the company rules, or where it is. That's sensible. But they can also affect somebody in a basement, with one bar of signal.

And talk to the business about how long a session lasts. If technicians have to sign in twenty times a day, they'll find a way around it. They repair things for a living. They're very good at finding ways around things.

## Part 6 (230 words, about 1.5 min)

### Five people at the rehearsal

**MARK:** Before go-live, you rehearse. And you need five accounts.

The first is a normal user. That's the everyday case. The second is somebody who is in many groups. Are the rights correct, or did one group quietly win?

The third is a new user. Is the record created in the way that you agreed? The fourth is a disabled user, and this is the only test where failure is the good news. They must not get in.

And the fifth is a user whose email address has just changed. Do they come back to the same record, or are they suddenly two people?

Then three more checks. Does signing out do what the security team expects? Does every integration run with its new key, in an environment that isn't production? And have you really rehearsed the break-glass steps, with a person, and not only with a paragraph?

### After the party

**MARK:** And then you're live. During the first weeks of support, look at the failed sign-ins every day. Most of the problems come from two places. The way that a person is recognised, or the group that they're in.

Every three months, compare the groups in Microsoft Entra ID with the security groups in Maximo. They drift. Everything drifts.

And keep the whole configuration described in one place. Then the next certificate, or the next upgrade, is a routine job for a quiet afternoon.

## Part 7 (150 words, about 1.0 min)

### This week

**MARK:** So here's your small job for this week. If you already have single sign-on, find the expiry date of the signing certificate. Put it in a shared calendar, with a name, and with a reminder well before the day.

If you don't have it yet, start with the list of system accounts. It's always longer than people think.

### Close

**MARK:** The article is on the SCAITECHS website, with the checklists and the links to IBM and Microsoft.

And our two hundred people on that Monday? In the better version of the story, the reminder arrives in good time. Somebody renews the certificate. At five to eight, two hundred people sign in, complain about the coffee, and never know that anything could have happened.

**NARRATION:** Thanks for watching. The Monday and its people were invented. Check the options for your own release with IBM and Microsoft, and let your security team approve the plan.
