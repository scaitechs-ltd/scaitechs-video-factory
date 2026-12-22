# Maximo and Microsoft Dynamics 365: Integration Routes and the Rules That Stop a Flow in Silence: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; API = "A P I"; REST = "rest"; ERP = "E R P". Read at about 150 words a minute.

Spoken words: 1450. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (88 words, about 0.6 min)

### Hook

**NARRATION:** A password expires on a Friday. Somebody repairs it on Monday. Everything is green again.

And not one more message arrives. Because over the weekend, Dynamics quietly crossed you off its list.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn which Dynamics three sixty-five you're really dealing with, the ways in and out of it for Maximo, the small rules that stop a flow without an error, and a daily check that proves both ledgers agree.

## Part 2 (148 words, about 1.0 min)

### Which Dynamics?

**ADA:** "We use Dynamics" isn't enough to design anything. Dynamics three sixty-five is a family. The members share a surname, and very little else.

Finance and Supply Chain Management is the larger finance system. Business Central is the one for small and mid-size organisations. And then there are Sales, Customer Service and Field Service, which keep their data in another place, called Dataverse.

Each has its own way in. So the first question in the first meeting is: which product, exactly, and who looks after it?

**CHALLENGER:** We have Field Service and Maximo. How do we connect those two?

**ADA:** First, ask whether you should. Field Service has work orders, bookings and assets of its own. So does Maximo. If both of them send engineers out, you don't need an interface. You need a decision.

From here on, let's stay with the two finance systems. That's where most Maximo interfaces go.

## Part 3 (106 words, about 0.7 min)

### Agree the flows first

**ADA:** A common split looks like this. Maximo sends approved purchase requests, receipts and the cost of work. Dynamics owns the suppliers, the orders, the invoices and the payments, and sends back what Maximo needs to know. In the middle sits something small that stores messages, spots repeats and translates codes.

Then one question shapes everything on the finance side. Does each Maximo transaction go to the ledger, or one total a day?

With a total for each account, the ledger stays small. The detail stays in Maximo, and a reference leads back to it. Many finance teams prefer that. Ask yours, and ask the auditor too.

## Part 4 (220 words, about 1.5 min)

### The larger system

**ADA:** Finance and Supply Chain Management shows its data through data entities. Think of a tidy shop window in front of a very large warehouse. You use the same window in different ways.

If a person is waiting for an answer, make a direct call. Keep it small. When the servers are busy, the system answers four twenty-nine, which means too many requests. It also tells you how long to wait. So wait that long, and then try again.

If you have thousands of rows at night, send a data package, which is one bundle. The answer comes later. And here's a trap. An accepted package isn't a loaded package. The status can say partially succeeded. Some rows are in, and the rest are in an error file. Microsoft deletes the files after seven days, so collect it.

And if you want to react when something happens in finance, use a business event. Finance sends a signal, for example to a queue in Azure, and you call back for the details.

Be careful with that one. By default, it retries three times, one second apart. After that, the event sits in an error log until a person sends it again. Three seconds is less time than it takes to restart almost anything. So somebody has to read that log every day.

## Part 5 (304 words, about 2.0 min)

### Business Central, and four hidden rules

**ADA:** Business Central has a standard interface for other programs, with suppliers, purchase orders, receipts, invoices and journals. The limits for the online version are published, and they're for each user. Six thousand requests in five minutes. Five at the same time. Those come from Microsoft's pages, read in December 2026, so check them again.

It can also call you when a record changes. That's a webhook, and it saves you from asking "anything new?" all day long. But it has four rules, and if you miss one, it stops without a word.

Rule one. A subscription lasts three days. Renew it, or it's gone.

Rule two. When you create it, and at every renewal, Business Central sends a test word. Your address has to send that word straight back.

Rule three is our Friday password. If your side is down, or answers with a server error, Business Central keeps trying, for up to thirty-six hours. But if your program answers "not authorised", it takes that personally. No retry. The subscription is deleted. On Monday you repair the password, and nothing arrives, because nobody is subscribed any more.

Rule four. If more than a thousand records change within thirty seconds, you get one notice for all of them, not a thousand.

**CHALLENGER:** So how do we live with something that fragile?

**ADA:** With three habits. Renew every day, not every third day, so one bad night costs nothing. Let your receiver do almost nothing: store the notice, say thank you, and do the real work later. And once a week, run a full comparison to close any gap.

One more surprise. In March 2026, Microsoft's list of records with webhooks had suppliers and purchase invoices on it, but not purchase orders. For those, ask on a schedule which orders have changed, or have your partner build something.

## Part 6 (197 words, about 1.3 min)

### The missing two hundred and fifty pounds

**ADA:** Now suppose everything runs. No errors anywhere. Is it right?

Here's an invented day. Maximo holds one thousand eight hundred and sixty cost transactions, for labour, materials and services. The interface groups them into forty-two journal lines.

Maximo's total is eighty-four thousand three hundred pounds. The total in Dynamics is eighty-four thousand and fifty.

Labour agrees, to the penny. Services agree. Materials are two hundred and fifty pounds short.

Somebody had issued one item to an account that the translation table didn't know. The program wrote a line in its log, left the item out, and carried on. It was very polite about it. It just didn't tell anybody.

So the team changed the rule. An unknown code now goes to a suspense account that finance has chosen, a waiting room for costs without a home, and it raises an alert. The journal always carries the full total. And the wrong line is visible the same day.

**CHALLENGER:** Two hundred and fifty pounds out of eighty-four thousand. Does it matter?

**ADA:** On one day, perhaps not. But the same unknown code will be back tomorrow. And a difference that nobody can explain costs more trust than it costs money.

## Part 7 (209 words, about 1.4 min)

### Three rules that save time

**ADA:** Three rules prevent most of this.

Give every batch a number, and never use it twice. Store it on the journal in Dynamics. Before you send a batch, ask whether that number is already there. Then a repeat does no harm.

Keep the translation of codes in a table, not inside a program. Then somebody in the business can correct a cost centre without waiting for a new release.

And respect closed months. A cost turns up in January with a December date. Do you refuse it, or post it in January with the original date in the text? Either can be right. Decide it now, not at five o'clock on the last day.

### Which route, then?

**ADA:** For most Maximo flows, our starting point is a queue with a small workflow, such as Azure Logic Apps. That's a judgement, not a measurement. For large night loads, use packages. If you run many systems with one team, a full platform can earn its keep. IBM App Connect Enterprise, for example, has documented connectors for Maximo and for the larger finance system.

A direct call from Maximo is possible too. But then Maximo has to handle a sign-in that expires, a retry that waits, and a memory for repeats. All three are easier outside.

## Part 8 (178 words, about 1.2 min)

### Tomorrow morning

**ADA:** Tomorrow morning, send one short message to your finance team. Which Dynamics three sixty-five product do we have, and who maintains it?

Then ask your Dynamics partner which standard entity covers each flow, and which fields your organisation has added. That list depends on your version, so nobody on the internet can give it to you. Including me.

If you already have webhooks, find out who renews them. If the answer is a long silence, start there.

And before go-live, test four awkward things. A repeat, a return, an unknown code and a closed month.

### Close

**ADA:** The article on the SCAITECHS website has a free Excel workbook for the daily check. Paste in the Maximo totals and the journal lines, and it shows the difference for each account, and every code without a translation.

Run it every day. The best result is a column of zeros, and it's surprising how fond of that you can become.

**NARRATION:** Thanks for watching. The figures were invented, so agree the routes and the rules with your own finance team and your Dynamics partner.
