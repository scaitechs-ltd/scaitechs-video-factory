# An API Gateway in Front of Maximo: Limits, Versions and One Safe Door: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; API = "A P I". Read at about 150 words a minute.

Spoken words: 1465. Estimated runtime at 150 wpm: 9:46 plus a 20 s end card.

## Part 1 (114 words, about 0.8 min)

### Hook

**NARRATION:** Three thousand calls a minute. Every one has a valid key. Every one is allowed. And every planner in the office is staring at a slow screen.

Nobody is attacking Maximo. It's a contractor's program, with one small fault. When the answer is empty, it asks again. At once.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

That contractor is invented. But the fault is easy to write. So today, you'll see how an API gateway stops it, and how to calculate a fair limit. Then, how to change an interface without breaking anyone. And two mistakes that let callers walk around the door.

## Part 2 (182 words, about 1.2 min)

### One door

**MARK:** An API is the way one program asks another for data. An API gateway stands in front of it, and receives every call before Maximo does.

It does three simple things. It checks who's calling. It counts the calls. And it refuses the ones above the agreed limit.

Think of a good doorman. The guest list tells him who may come in. But he also counts, and when the room is full, he says: not now, sir, try again in a minute.

**CHALLENGER:** Do we need one? We've got two internal systems calling Maximo.

**MARK:** Then probably not. It's one more system to pay for, and to watch. Two trusted internal callers don't justify it.

It starts to help when an organisation outside yours calls the API. Or when more than a few callers share Maximo with your users. Or when you have to change an interface while old callers still use it. Or, my favourite, when nobody can say who sent yesterday's calls.

One thing it isn't. A gateway guards calls that want an answer now. It normally doesn't store messages for later.

## Part 3 (321 words, about 2.1 min)

### Calculate, don't guess

**MARK:** Now the limit. Too high, and it protects nothing. Too low, and it stops honest work. So don't guess.

Measure first. How many calls a minute can Maximo answer, while users are still working normally? Test that on a copy of production.

Invented figures. The answer is twelve hundred. The team keeps three hundred in reserve, and shares out nine hundred.

Then look at each caller's real peak. The portal: a hundred and fifty. It gets three hundred. The contractor: a hundred. It gets two hundred and forty. The reporting job: sixty. It gets a hundred and twenty. And a finance check peaks at twenty, and gets sixty.

Everyone has at least twice their normal peak. So a busy morning doesn't stop anyone. Together, the limits come to seven hundred and twenty, and a hundred and eighty stay free for the next partner.

Now let the contractor's program go wrong again. It sends three thousand. Without a gateway, all of them reach Maximo, plus two hundred and thirty from everyone else. With the limit, two hundred and forty get in. Together with the others, that's four hundred and seventy. Well below twelve hundred.

The gateway refuses two thousand, seven hundred and sixty calls a minute. And only the contractor notices. That's the beauty of it.

### Count the weight, too

**MARK:** A limit on calls says nothing about their weight. Two hundred and forty calls, with a thousand records each, is two hundred and forty thousand records a minute. With two hundred on each page, it's forty-eight thousand.

So limit the page size as well. Maximo has a system property for that, for everything, or for one object structure, which is one set of data that callers can ask for. The names are in the article. IBM's guide was written for Maximo seven point six, so check them on your release. And test first. A caller that asks for large pages today will simply get an error.

## Part 4 (198 words, about 1.3 min)

### What the caller hears

**MARK:** The article has a complete example rule, for Azure API Management. Other gateways have similar ones. For one partner, it sets the limit and the page size. It removes any Maximo login that the partner sends. And it adds a separate Manage key, which the partner never sees.

One warning if the partner also writes data. Put the page size only on the read operations. And test the rule outside production first.

When a caller goes over the limit, it receives an answer with the number four two nine. Too many requests. With it comes a header, a short note attached to the answer. It's called Retry-After, and it says how many seconds to wait.

Agree in writing that the partner's program respects that number. A program that ignores it, and knocks again at once, just collects more refusals.

**CHALLENGER:** So we can use those counts for the monthly bill?

**MARK:** No. Microsoft says itself that rate limiting is never completely accurate, and each gateway counts alone. With two regions, a caller can use its limit twice. The longest counting period for this rule is three hundred seconds. For daily or monthly totals, use a quota. That's a different rule.

## Part 5 (222 words, about 1.5 min)

### Two side doors

**MARK:** So you've built a very fine front door. Now walk around the building, because there are usually two others.

The first one: the partner still has the old Manage key. If that key works, the old direct address works too. So move the partner, test, and then revoke the old key. That last step is the one people forget, because everything already works.

The second one is sneakier. It's inside Maximo's own answer.

Large results arrive in pages, and each page contains a link to the next. If that link names the Maximo server, the caller's second call goes straight there. Past the doorman, with a polite wave.

Here's how it looks from the other side. An invented partner receives two hundred records through the gateway. The next call fails. So the partner reports, quite seriously, that Maximo has only two hundred assets. The link pointed to an internal server name.

IBM's guide describes a request header that sets the public address used in links. That page is also written for seven point six, so test it on your release. And test every partner with a result of at least three pages. One page proves nothing.

### And don't lock out your own people

**MARK:** One caution. Browser screens and mobile apps call Manage too, sometimes on similar paths. Before you block a path for everyone, test a whole working day.

## Part 6 (217 words, about 1.4 min)

### Change without breaking

**MARK:** There's another reason to like this door. Without it, partners call Maximo directly, and any change reaches all of them on the same day. With it, they call a name that you publish, with a version in it. Work orders, version one. What stands behind that name can change.

Two kinds of change. A new optional field, or a better description, breaks nobody. That's a revision, and the address stays the same. But if you remove a field, rename it, or change what it means, somebody will break. That's a new version. A new address, and both run side by side for a while.

In our invented plan, version one runs for thirty-four weeks. Version two appears in week eight. Partners move over the next twenty-two weeks. And in the last four, the team calls the people who are still on the old one.

There are two standard headers for this, from the internet's own standards body. One is called Deprecation, from March twenty twenty-five. It says from which date callers should stop using a version. The other is Sunset, from May twenty nineteen. It says when the version may stop answering.

Use them. But most partners won't read them. So look in the gateway's log, see who still calls version one, and pick up the phone.

## Part 7 (211 words, about 1.4 min)

### Tomorrow morning

**MARK:** Tomorrow morning, start with a list. Every caller, with its normal and its highest calls a minute. If you can't fill it in, you've just learned why you may need a gateway.

Then measure what Maximo can answer while users work. And move one partner. Only one, with its own limit.

Give that partner three tests. A result of three pages. A call that gets refused. And a very long call, because every device on the way has its own time limit, and the shortest one wins.

When all three pass, revoke the old key. Yes, that step again.

And set one alert. If a caller is refused for ten minutes, somebody should know. A refused caller is often the first sign of a fault on the partner's side. Call them. For once, you'll be the one with good news: we've found your bug.

### Close

**MARK:** A valid key says who may come in. It doesn't say how often. That's your decision, and now you can calculate it.

The rule, the table and the sources are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The figures were invented, and the sources were checked in December 2026. Test the limit, the page size and the links on your own release, outside production.
