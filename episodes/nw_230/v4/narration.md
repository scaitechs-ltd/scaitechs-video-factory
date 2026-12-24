# Certificates and Secrets in Maximo Application Suite: Renew Them Before They Stop You: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); API = "A P I"; CA = "C A"; DNS = "D N S"; TLS = "T L S". Read at about 150 words a minute.

Spoken words: 1327. Estimated runtime at 150 wpm: 8:51 plus a 20 s end card.

## Part 1: Hook (80 words, about 0.5 min)

### Hook

**NARRATION:** Monday morning. The servers run, the database answers, and every light on the dashboard is green. Nobody can open Maximo. A date passed at midnight.

**MEI:** I'm Mei, an AI-generated presenter. This is general information, not advice, and the sources are in the article.

Today: the certificates, keys and passwords inside Maximo Application Suite, and the dates when they stop. You'll learn who renews what, how to keep it all in one register, and the last test that most people skip.

## Part 2: Five dates (242 words, about 1.6 min)

### Cards and secrets

**MEI:** Two words first. A certificate is an identity card for a system. It proves that you're talking to the right server, and like most identity cards, it has an end date.

A secret is something a system must keep private: a password, a key or a token. Some have an end date. Others live for years, until somebody changes them, and forgets one place.

Changing a certificate can take minutes. The hard part is that the dates live in many places, and each team thinks another team is watching.

### What stops, and who notices

**MEI:** What happens when each one ends?

The public certificate of the suite: browsers and phones refuse to connect. The certificate of a database or a partner: that connection fails. The certificate or secret for sign-in: nobody gets in. The key of one interface: that interface stops.

Those four are loud. The fifth is quiet.

It's the IBM entitlement key, which lets the platform download IBM's software. Programs that already run don't need it. So on the day it ends, nothing happens.

Then, weeks later, a server restarts. OpenShift moves the work to another server. That one may have to download the software, and it can't. Only now does Maximo fail to start.

There's a sixth date to ask about: the licence file that carries your AppPoints. What the suite does after its end date depends on your version and your agreement. That's to confirm with IBM. Put the date in the register anyway.

## Part 3: Let the machine renew (243 words, about 1.6 min)

### Automatic and manual

**MEI:** Some of this work, a machine can do. On OpenShift, a component called cert-manager requests certificates and renews them. By default, IBM's automation asks for one year, and renews thirty days before the end.

There's also a manual mode. You bring your own files, for the core and for each application. Company policy may demand that. But then you renew every one yourself.

**CHALLENGER:** So if it's automatic, I can forget about it?

**MEI:** Please don't. The machine can fail quietly. An address changes. The password for the DNS service ends. A firewall blocks the certificate authority, the organisation that signs the certificates.

And the old certificate still works for thirty days, so nobody notices. Watch the date, not the setting.

### Shorter lives

**MEI:** Public certificates also live for a shorter time now. The rules come from the CA Browser Forum, in a ballot of April 2025. The old maximum was three hundred and ninety-eight days. Since the fifteenth of March 2026, it's two hundred. From March 2027, one hundred. And from March 2029, forty-seven days.

That covers certificates that public browsers trust. Your own internal authority is outside the rule.

What does that mean for somebody who renews by hand? Take an invented example. Six certificates, two hours for each renewal, each one renewed after two thirds of its life. Under the old rule, about seventeen hours a year. At forty-seven days, a hundred and forty hours.

Eight times the work, and more chances to forget one.

## Part 4: Find the dates (156 words, about 1.0 min)

### Two checks

**MEI:** So find your dates. The article has two checks, and both only read.

The first lists what cert-manager looks after, with the end date and the next planned renewal. If that renewal date is already in the past, you have your early warning. The machine tried, or should have tried, and the certificate is still the old one.

The second reads every stored TLS certificate, including the ones that people loaded by hand. It prints a name and a date, never the private key.

Be careful with that second one. It needs the right to read secrets, and that's a strong right. In Kubernetes, the system under OpenShift, a secret is only encoded. Anyone allowed to read it can see what's inside. Give the right to few people. Never paste the full output into a ticket or a chat.

Neither check finds passwords, interface keys, or certificates you added as trusted. For those, you need people.

## Part 5: One register (165 words, about 1.1 min)

### Six questions

**MEI:** And people need one register. For each item, it answers six questions. What is it? Where is it stored? Who owns it? Who renews it? When does it end? And how do we test the new one?

Write where the value lives. Never the value itself. Otherwise you've built a very tidy gift for a thief.

Then give each line its own lead time. That's the number of days you really need. A certificate that a partner must load on their side may need six weeks. A password that only you use may need one day. One rule of thirty days is too late for the first, and too early for the second.

**CHALLENGER:** While we're there, shouldn't we change the Manage encryption keys every year as well?

**MEI:** Not like an ordinary password. The content of the database depends on those two keys. Changing them has its own IBM procedure, with a backup and a rehearsal. Put them in the register with that note beside them.

## Part 6: One afternoon, fourteen dates (156 words, about 1.0 min)

### The invented team

**MEI:** Here's a team, invented for this example. On the first of February, it collects its dates, and finds fourteen.

Five suite certificates, which the machine renews. Three partner certificates. Three interface keys. One sign-in secret. One IBM entitlement key. One licence file.

So the machine looks after five. The other nine depend on a person. And when they ask who owns the entitlement key, the room goes quiet. Nobody knows.

Two lines need action now. A partner certificate ends on the eighth of March. That's thirty-five days away, and it sounds comfortable. But this partner needs forty-two. They're already a week late.

The sign-in secret ends on the fifteenth of February. That's in fourteen days, and its owner has changed jobs.

The team calls the partner the same day, and fixes the secret that week. The afternoon cost four people three hours. Without it, single sign-on would have stopped in the middle of February, for everybody.

## Part 7: Renewed is not working (163 words, about 1.1 min)

### From the outside

**MEI:** Now the step that people skip. A new certificate in the cluster proves nothing to a technician with a phone. The running program may still use the old one. A partner may not trust the new authority.

So work in order. List who must trust the new certificate. Send a new authority to partners first. Renew in test, then in production. Then test from outside, the way a browser does. And write the new date in the register.

The article has a command for that outside test. It returns an error when fewer than thirty days are left, so a scheduled job can send an alert.

Then let one real person sign in, open one work order, and synchronise one mobile device. Send one test message to each partner.

And for the quiet one, the entitlement key, let one test pod download its software again after each change. Don't wait for a server to fail at night, and ask the question for you.

## Part 8: Tomorrow morning (122 words, about 0.8 min)

### Action and close

**MEI:** Tomorrow morning, run the two checks and save the dates. Then ask the other teams for theirs: identity, database, partners, and whoever looks after the licence.

Give each line one owner and one deputy. Send the alerts to a team mailbox, never to one person. People change jobs. Mailboxes stay.

Then look at the register on the first Monday of every month. It takes twenty minutes when nothing is wrong.

The names and defaults here come from IBM's public automation as it stood in December 2026, so check your own release. The checks and a register in Excel are in the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. Everything in that register will end one day. Choose the day yourself.
