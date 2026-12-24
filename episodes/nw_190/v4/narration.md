# Replace Integration Passwords With API Keys in Maximo Application Suite 9.2: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 420. Estimated runtime at 150 wpm: 2:48 plus a 20 s end card.

## Part 1 (138 words, about 0.9 min)

### Hook

**NARRATION:** Imagine an office where every visitor uses the same key. When somebody leaves a door open, nobody can say who it was. And when the lock changes, everybody is stuck outside.

**MARK:** Many integrations with IBM Maximo still send a user name and a password with every call. Sometimes, several systems share one account.

I'm Mark, an AI-generated presenter. SCAITECHS is independent, and isn't affiliated with IBM.

Here's the message. In Maximo Application Suite 9.2, give each external system its own API key, not a shared password.

### Why it matters

**MARK:** An API key is a long secret code that one system sends to identify itself.

A shared password can expire, and then the calls between the systems fail. A shared account also hides which system did what. With one user and one key for each system, the audit trail names the system.

## Part 2 (282 words, about 1.9 min)

### Five steps

**MARK:** So here are five steps to a safe key.

Number one. Create one integration user for each external system. Give that user access only to the data and actions that its system needs.

Number two. Create the key for that user, in the API Keys application. The key has the permissions of the user, and nothing more.

Number three. Set an expiry date, where your release and your security policy allow one. Write down the renewal date.

Number four. Keep the key in the secret store of the calling system. Never put a key in a script or in source control.

Number five. Send the key in the request header, not in the web address, because web addresses often end up in logs. If the calling system can't send its own headers, don't put the key in the address. Add a small integration layer that sends the header.

### Test and renew

**MARK:** Before you connect the real interface, test the key on a non-production system, with one read-only call. If the call is rejected outright, check the key. If the key works for one set of data but not for another, check the user's security group.

And plan the renewal. Each user can hold only one API key at a time. To change a key, you revoke the old key and create a new one, inside a short window agreed with the interface owner.

When you retire an integration, revoke its key and deactivate its user on the same day.

### Close

**MARK:** The steps and an example call are in the article on the SCAITECHS website.

One system, one user, one key.

**NARRATION:** This is general information, not advice. Follow your own security policy, and test outside production first.
