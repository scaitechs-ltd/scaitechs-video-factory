# Single Sign-On for Maximo Application Suite With Okta: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SAML = "sam ull"; SCIM = "skim"; LDAP = "ell dap"; API = "A P I"; ID = "I D"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1330. Estimated runtime at 150 wpm: 8:52 plus a 20 s end card.

## Part 1 (78 words, about 0.5 min)

### Hook

**NARRATION:** It's Monday morning. Okta says: welcome. Maximo says: who are you?

Both systems are working exactly as they were told. And your user is still outside.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn how Okta and Maximo Application Suite talk to each other, how to find the people who would fail before they call you, and how to survive the day when a certificate changes.

## Part 2 (148 words, about 1.0 min)

### Who you are, and nothing more

**MARK:** Okta is an identity provider. It checks the person, and tells other applications the result.

Think of the front desk of a building. Okta looks at your papers and gives you a signed note with a name on it. The suite reads the note, and looks for that name on its own list. If the name is there, you're in. What you may do inside is decided by the suite, not by Okta.

The common protocol for this is called SAML, version two. The signed note is an assertion. And the name on it is the Name ID. Remember that one. Most of the trouble in this video comes from that single field.

On the other side, the suite keeps a matching value for each user. We'll call it the SAML ID. In many systems it's the same as the user ID. Check yours before you compare anything.

## Part 3 (167 words, about 1.1 min)

### Exchange two files

**MARK:** Microsoft publishes a tutorial for connecting the suite to its own identity service. In December 2026, we found no equivalent page for Okta. So ask Okta or IBM whether a ready-made integration exists. If not, you build a custom SAML application in Okta. It's the short part of the work.

First, download a small file from the suite, called metadata. It holds two addresses. Copy them into Okta. Don't type them from an example on the internet, because one missing character gives you an error that explains very little.

Then choose which name Okta will send. Load Okta's own metadata file into the suite. And assign a small test group. Not the whole company. Not yet.

**CHALLENGER:** Can't Okta send the security groups at the same time?

**MARK:** Don't count on it. The IBM pages on SAML that we read don't mention groups in the assertion. They say that the suite handles access itself. So manage groups through synchronisation or by hand, and confirm any other design with IBM.

## Part 4 (303 words, about 2.0 min)

### Which name should Okta send?

**MARK:** Now the long part. The people.

In many older Maximo systems, a user ID is a short code. J Smith, in capitals, as one word. In Okta, the user name is often an email address. If you send the email address, and the suite expects the short code, nobody matches. Not one person.

You have three choices.

Send the email address. It's already in Okta. But it can change with a new surname, and it rarely matches old user IDs. Better for new systems.

Send an employee number. It never changes. But contractors may not have one, and you'd have to rename the users in Maximo, which is a project of its own.

Or send the existing Maximo user ID. You add one attribute to the Okta profile, fill it for each person, and send that. The old records keep their names. For an upgrade from seven point six, it's usually the calm choice.

### Thirty phone calls

**MARK:** Then test the match, on paper, before anybody signs in. Export two lists: the people in Okta, with the value Okta will send, and the active users in Maximo. A small script compares them, and changes nothing.

Here's an invented result, for six hundred people. Five hundred and seventy match exactly. Twenty-two differ only by capital letters or a space. And eight don't exist in Maximo at all.

So thirty people would fail, or need a check. That's five per cent, and on a slide it looks tiny. At the service desk, it's thirty calls before nine o'clock.

Test the twenty-two for real, because the behaviour may depend on your configuration. Better still, correct the values in Okta.

The script also shows the opposite: people active in Maximo, but missing in Okta. They're often leavers, contractors or integration users. A useful list, even if you never touch single sign-on.

## Part 5 (194 words, about 1.3 min)

### Joining and leaving

**MARK:** SAML answers a question at the door. It doesn't promise that a user record exists, and it doesn't remove one when somebody leaves.

So who does? In a small team, an administrator, with a clear request process. In a larger one, a shared directory can feed both Okta and the suite.

The third way is called SCIM. It's a standard for sending users and groups from one system to another, and IBM names Okta as an example.

Check it carefully for version nine point two. The IBM page we read describes nine point zero, and users now live in the Manage database. A partner reports that IBM asks teams to review the SCIM changes before the upgrade. So confirm the steps for your release.

If you use it, watch the token, the secret that lets Okta write to the suite. It can end. And when it does, joiners and leavers simply stop, without any noise. Write its end date next to the certificate date.

When a person leaves, disable them in Okta first. That stops new sign-ins. But a session that's already open can continue for some time. Measure how long, in your tests.

## Part 6 (121 words, about 0.8 min)

### Whose fault is it?

**MARK:** When a sign-in fails, two teams start sending each other polite emails. One question saves them the trouble. Did Okta record a success?

If there's no event at all, the request never arrived. Look at the address, the network and the browser.

If Okta refused, the person isn't allowed in. Look at the assignment, the policy and the second factor.

And if Okta accepted, but the suite refused, compare the Name ID with the SAML ID. Then check the certificate, the clock and the addresses.

**CHALLENGER:** Can I paste the assertion into one of those free decoder websites?

**MARK:** Please don't. It holds personal data, and for a few minutes it may still be a valid ticket. Decode it on your own machine.

## Part 7 (155 words, about 1.0 min)

### The helpful click

**MARK:** Now the certificate. Okta signs every assertion, and the suite checks the signature. When Okta starts to use a new certificate, the suite must already know it. If it doesn't, new sign-ins fail.

An invented story. At eleven in the morning, an Okta administrator sees a warning about an old certificate, and helpfully activates the new one. By five past eleven, nobody can enter Maximo.

It was a good person, doing a sensible thing. They just didn't know that another system depended on it.

So plan it. Create the new certificate, but don't activate it. Test on another suite. Agree a window, and have the emergency account ready. Then change both sides in the same window, and watch the logs.

In our illustrative plan, that starts nine weeks before the old certificate ends. Put the date in two calendars, one for each team. And write the owner's name in the notes of the Okta application.

## Part 8 (164 words, about 1.1 min)

### Tomorrow morning

**MARK:** Tomorrow morning, start with two dates and one comparison.

Ask when the signing certificate ends. If you use SCIM, ask when its token ends. Then export the two lists of users, and compare them. You'll know your real number before anybody has a bad Monday.

Before go-live, test more than the happy case. A person who isn't assigned must be refused. A disabled person must be refused. A technician must sign in on a real mobile device. The emergency account must work without Okta. And every interface must work with its own API key, because single sign-on is for people.

### Close

**MARK:** So, when Okta says welcome, make sure that Maximo recognises the name. That's most of the project, in one sentence.

The comparison script and the runbook for a bad morning are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The examples were invented and the sources were checked in December 2026. Confirm every step for your own release with IBM and Okta.
