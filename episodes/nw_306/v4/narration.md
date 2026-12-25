# Small Web Apps on Maximo Data: Read, Request or Change?: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 576. Estimated runtime at 150 wpm: 3:50 plus a 20 s end card.

## Part 1 (86 words, about 0.6 min)

### Hook

**NARRATION:** A tap is dripping. Someone opens a small web page, types a few words and presses Send. The Wi-Fi is weak, and nothing happens. So they press again. And again. And again. One dripping tap, four service requests.

**ADA:** I'm Ada, an AI-generated presenter. The tap is an invented example. SCAITECHS is independent, and isn't affiliated with IBM.

Here's the message. Before you build a small app on Maximo data, ask what it does to the record. Does it read, does it request, or does it change?

## Part 2 (187 words, about 1.2 min)

### Sort the idea

**ADA:** Reading is the lightest. To show last night's list, a reporting copy is enough. To show one record right now, use Maximo's REST API, and only read.

Raising a request also goes through the API. Ask IBM how the people who raise requests count.

Changing a work order is a bigger project, even with only one button. And a technician's whole day? Look at Maximo Mobile first, with its normal licence.

### Count the people

**ADA:** What about licences? Your app may connect with one account. That doesn't turn sixty people into one.

For Maximo 7.6, ask IBM in writing first, even if the app only shows data.

For Maximo Application Suite 9.1, IBM's guide asks for entitlement when another application creates or changes work orders or assets, changes a status, or does supply chain work that starts in Maximo. A shared account doesn't change that. Taking data out only for reporting is different. The guide asks for no entitlement there, but confirm it for your agreement. The guide doesn't name live reading by an outside tool, so ask about that too.

For 9.2, check its own guide. We didn't read it.

## Part 3 (160 words, about 1.1 min)

### Never write into the tables

**ADA:** Now, the golden rule. Never write straight into Maximo's tables.

It looks so quick! You change one status, and you're done. But in Maximo, a status change is more than one field. Maximo checks if the change is allowed, and writes the history. It may also start a workflow, or touch costs. A direct write skips all of that. The record looks right on one screen, and wrong on the next.

### A server in the middle

**ADA:** So how do you build it safely? Put a small server of your own between the page and Maximo.

The key stays on that server, never in the page. The server knows who signed in, and which sites that person may see. And the real person's name travels with each request.

And our dripping tap? The page gives each form its own reference, and blocks the button while it waits. The server checks that reference before it creates anything. So a second try later doesn't make a second request.

## Part 4 (143 words, about 1.0 min)

### Know when to stop

**ADA:** Some work isn't for a small helper. If people need to work without a signal, that's a product, not a helper. And for permits, isolation and safety checks, you need an approved process. A competent person decides what any app may record.

Set a limit for screens at the start, too. In our invented example, six screens cost about three times as much as one, over five years. Maximo entitlement isn't included.

### Close

**ADA:** There's a short Python example in the article on the SCAITECHS website. We ran it against a small test server, not against Maximo. It has no sign-in, no call limit and no log, so add all three. And test it on a copy of your system first.

Read, request or change. Sort the idea first, and then build.

**NARRATION:** This is general information, not legal advice. Your own agreement with IBM decides.
