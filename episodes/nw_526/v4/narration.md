# Moving Workflow Steps to Cloud AI: Architecture, Cost and Limits: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; API = "A P I"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1480. Estimated runtime at 150 wpm: 9:52 plus a 20 s end card.

## Part 1 (102 words, about 0.7 min)

### Hook

**NARRATION:** On Sunday night, a key expires. On Monday morning, a hundred and forty requests are waiting, and the AI hasn't answered one of them.

Is that a disaster, or a normal Monday? It depends on what you built before.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not legal advice, and the sources are in the article. The team, the prices and the times are invented.

You'll learn how to connect an AI service to a Maximo workflow without making Maximo wait. We'll close a door that many teams don't know about. And we'll calculate what a thousand decisions really cost.

## Part 2 (137 words, about 0.9 min)

### Never make Maximo wait

**ADA:** Can an AI step sit in the middle of a workflow? Yes, if Maximo never depends on it.

If the workflow calls the AI directly, a slow answer keeps a user waiting. So put a queue in between. Maximo sends a small message and carries on. The queue holds the message until the AI is ready. Now a slow answer only makes the queue longer.

### The gate

**ADA:** The AI service never writes to Maximo, and it has no Maximo password. Between them stands a gate, a small program that you own.

The AI proposes. The gate checks the answer against fixed rules, writes a log, and returns a suggestion. Then a person decides in the normal workflow.

Good first steps are reading a document, or sorting a free-text request. Approvals, status changes and safety steps stay where they are.

## Part 3 (217 words, about 1.4 min)

### The door you have to close

**ADA:** Now for the door. The Maximo API can do more than read. IBM's guide shows how a program can start a workflow, and how it can accept or reject an assignment.

An API key works with the rights of its user. If that user has an assignment, a program can approve it. And the workflow continues as if a person had decided.

**CHALLENGER:** We'd never tell the AI to approve anything. Isn't that enough?

**ADA:** No, an instruction isn't a lock. Take the right away.

Give the gate its own user. Never use the key or the account of a person, an approver or an administrator. The gate's user never receives assignments, and is nobody's delegate. It has no access to assignments through the API. It can't start or administer a workflow, and it can write only to the suggestion fields.

Then prove it. In a test system, use the gate's key and try to change a status, start a workflow, and complete an assignment. All three must be refused.

There's a quieter trap too. Some workflows contain a wait node, which listens for an event on the record. A change through the API can be that event. So even a saved suggestion could move a waiting workflow. Check your wait nodes before you write to the same record.

## Part 4 (260 words, about 1.7 min)

### Send little

**ADA:** What do you send to the AI? As little as possible. Free text often contains names, phone numbers and door codes. Send only what the step needs.

And ask for even less back. The number of the message, one value from a fixed list, a confidence number, and the version of the model. If a list will do, don't accept free text.

### Let the gate say no

**ADA:** The gate has several reasons to refuse. The answer isn't on the list. The confidence is too low. The same message was already handled. Or the text contains a safety word, like gas or smoke.

But a word list is a net with holes. It misses spelling mistakes and other languages. So urgent and safety calls need their own route to a person, before any AI step.

And one check is easy to get wrong. Before it saves anything, the gate must read the record again. Somebody may have changed it since the question was sent.

**CHALLENGER:** If the model is ninety per cent confident, can't we just trust it?

**ADA:** Not yet. Confidence is only a number from the model. It doesn't always mean right nine times in ten. Test it on your own closed records, then choose the limit. And test again when the model changes.

### Make the check real

**ADA:** The person at the end must be able to say no as well. Show the source beside the suggestion, and make "change" as easy as "accept". If people never change anything, ask why. And don't set a target like two hundred approvals in an hour. It turns the check into a click.

## Part 5 (239 words, about 1.6 min)

### Plan the bad day

**ADA:** The AI will be down one day. So plan that day before the first message.

After several failures, the calls pause. After an agreed time, the record goes to a person without a suggestion, and people work as they did before.

Remember our Monday? In that invented example, the calls paused after five failures. After thirty minutes, each request went to the service desk by hand. Nothing was lost. Later, somebody changed the key, and ninety-five late answers arrived. The gate refused them, because people had already sorted those records.

The team then added an owner for every key, and an alert for old messages in the queue.

### Quiet failures

**ADA:** Some failures make no noise. One example is Microsoft's AI functions in Fabric Data Warehouse, a preview in September twenty twenty-six. By default, they return an empty value when a text can't be processed. Read an empty answer as "a person decides". Never read it as "no problem found".

Late answers are quiet too. A person has already decided, and then the suggestion arrives. So the gate also checks that the step is still open.

And practise all this. Switch the service off for an hour in a test system, and ask a user what they saw.

And watch for the circle. The gate saves a suggestion, the save sends a new message, and the message starts a new question. Let your filter ignore the changes made by the gate itself.

## Part 6 (231 words, about 1.5 min)

### A thousand decisions

**ADA:** Now, the money. Our invented team sorts three thousand requests a month. An hour of work costs thirty pounds. By hand, each request takes four minutes, so a thousand decisions cost two thousand pounds.

With the AI, a thousand decisions cost one thousand one hundred and forty pounds. A person still accepts each job, but that click is the same in both methods, so it isn't counted.

Where does the money go?

Reading and the language model cost twenty-six pounds together. That's about two per cent.

The gate sends three hundred of the thousand to people, without a suggestion. That's six hundred pounds. Repairing wrong suggestions costs two hundred and ten. Support costs three hundred. The small rest is for the queue and the logs.

**CHALLENGER:** So we should look for a cheaper model?

**ADA:** Here, it would save almost nothing. Fewer errors, and fewer requests without a suggestion, would save far more. People are the big cost, even in an AI project.

### When it doesn't pay

**ADA:** Volume matters too. Support costs nine hundred pounds a month, even in a quiet month. At five hundred requests a month, a thousand decisions cost two thousand six hundred and forty pounds. That's more than doing it by hand.

In this example, the two methods meet at about seven hundred and seventy-six decisions a month. And the time to build the solution isn't included. Add it to your own calculation.

## Part 7 (143 words, about 1.0 min)

### Questions for other people

**ADA:** Some questions aren't technical, so ask them early.

Ask IBM, in writing, whether the integration user needs a licence, and whether indirect users count. We couldn't confirm either answer.

Ask the AI provider if your text is used to train a model, where it's processed, and how long it's kept. And ask your data protection lead which personal data leaves the company. Rules depend on the country. Take extra care when a system decides something important about a person, and no human is really involved.

If you run Maximo Application Suite nine point two, look at its own AI Service first. Check the official pages for releases, limits and prices, because they change.

One risk remains. A document from outside can contain instructions for the model. The fixed list, the few rights and the person limit the damage. They don't remove the risk.

## Part 8 (151 words, about 1.0 min)

### Tomorrow morning

**ADA:** Tomorrow morning, choose one step that only prepares a decision. Count how many records go through it in a month, and how many minutes each one takes. Put your own numbers into the calculation. You may find that the step should stay as it is.

If it pays, test on closed records without personal data. Then run the new step beside the old one for some weeks. People decide without seeing the suggestion, and you compare. If the results are poor, you've lost little.

The article on the SCAITECHS website has the full cost table, the checks for the gate, and the order to build it in.

### Close

**ADA:** Let the AI prepare. Let a person decide. And make sure the work goes on when the AI doesn't.

**NARRATION:** Thanks for watching. The team, the prices and the times were invented. Test the design on your own release, and ask IBM about your licences.
