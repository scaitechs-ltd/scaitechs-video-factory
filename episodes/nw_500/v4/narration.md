# Split a Large User Story Until You Can Show It: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M"; EAM = "E A M"; INVEST reads as a word. Read at about 150 words a minute.

Spoken words: 1471. Estimated runtime at 150 wpm: 9:48 plus a 20 s end card.

## Part 1 (104 words, about 0.7 min)
### Hook

**NARRATION:** Week two, and the story is half finished. Week four, ninety per cent finished. Week eight. Still ninety per cent finished.

It's a web form for reporting faults. Nobody's slow, and nobody's lazy. The story is simply hiding eight different pieces of work, and the last one is waiting for another team.

**MARK:** I'm Mark, an AI-generated presenter.

I'll show you how to cut a story like that, so you can show something real every week or two. How to write examples that somebody can test. And which work shouldn't be a user story at all.

The team, the estimates and the figures are invented.

## Part 2 (306 words, about 2.0 min)
### A promise to talk

**MARK:** A user story is a short promise to talk about a need. Who needs something, what they need, and why. "As a building user, I want to report a fault online, so that I don't have to phone." The conversation adds the details.

This works for setting up a CAFM or an EAM system too, not only for programming.

A well-known list from 2003 gives six qualities of a good story, under the word INVEST. Two of them love to fight in system projects. A story should be valuable, and it should be small.

Teams often reach small by losing valuable. They cut the story into layers. First the fields, then the screen, then the message to the help desk. It's tidy, it's easy to share between specialists, and nobody can use anything until the last part is finished.

So cut through the work, not along the layers. Take one small case, from start to end. One building, one kind of fault, from the form to the help desk. It's narrow, but a real person can try it. And you can stop after any slice.

### Five places to cut

**MARK:** Where can you cut? Try five questions.

Who can start alone? One building, before forty.

Which case is the most common? Lights and heating, before every possible fault.

What can we do by hand at first? In slice one, nobody checks for duplicates automatically.

Which field can come later? The photo can wait. The room can't.

And the last one hurts specialists a little. Can a person be the interface, for two weeks? The help desk copies the first requests by hand.

**CHALLENGER:** Copying by hand? Isn't that exactly what we wanted to stop?

**MARK:** Yes, and you will. It's a step, not the final state. But somebody who copies ten requests by hand also learns which fields are missing. That's cheap knowledge.

## Part 3 (283 words, about 1.9 min)
### What you never cut

**MARK:** Now the one thing you never cut away "for later". Safety, and access rights.

An online form isn't the way to report an emergency. So the very first slice already shows, above the first question, what to do in an emergency, and which number to call at once. The caller must not have to choose, type or send anything to see it.

In Great Britain, the National Gas Emergency Service answers day and night, on oh eight hundred, one one one, nine nine nine. Other countries, and other gas supplies, can have another number.

A competent person responsible for safety approves that text before the form opens to anybody. And if the form holds personal data, the first slice needs the correct access.

### Eight slices

**MARK:** So here's how our invented team cut its story.

Slice one is one building and two kinds of fault, with the emergency notice at the top. Two days. Then a reference number for the caller. One day. Then all kinds of fault. Two days.

After five days, one building can report everything. For real.

Then the caller can see the status. Then the request becomes a job without any copying. Then a photo, then a warning about the same fault in the same room. And last, all the buildings.

Together, that's sixteen working days.

**CHALLENGER:** So it's the same amount of work?

**MARK:** Exactly the same. Splitting doesn't make work disappear. It changes when you learn, and what you hold in your hands if the time ends early.

It also gives the owner a real choice. After slice five, the team asked, "Photo next, or all the buildings?" The owner chose the buildings. With one large story, nobody could even have asked.

## Part 4 (252 words, about 1.7 min)
### Examples, not adjectives

**MARK:** "The form must be easy and quick." Wonderful. Now try to test that.

You can't test an adjective. You can test an example. So sit with one person who'll use the result, and one who'll build it, and write down real cases.

A normal one. Room two point one four, "light does not work". The caller sees a reference number, and the help desk sees the room.

An edge. The caller doesn't know the room number. They choose the floor, and write, "next to the lift". The request still arrives.

A refused one. The text is empty. The form says what's missing, and keeps everything else.

And a dangerous one. The caller smells gas. The emergency number is at the top of the page before they touch the form. If they still choose or type "smell of gas", the form doesn't take a normal request. It says, call this number now, and don't wait for an answer here.

Four examples are often enough for one slice. If you need twelve, you probably have more than one slice.

### Cards on the table

**MARK:** There's a method called example mapping. You put the rules, the examples and the open questions on a table, as cards. Then you look at the table.

Many rules? The story is probably too big. Many examples for one rule? That rule may be hiding several others. Many questions? You still have a lot to learn.

A story with one open question can start. A story with five needs a conversation first, not a developer.

## Part 5 (255 words, about 1.7 min)
### A task in fancy dress

**MARK:** Now a sentence you may have met before. "As a system administrator, I want an index, so that the database is quicker."

That's a task in fancy dress. The form adds nothing. We'd write it as a plain task, and say what the result must be.

To be fair, not everyone agrees. The British government's service manual wants teams to use stories to track everything they need to do. So follow the rule of your organisation.

For us, there are four kinds of item. A story says what a user can do now. A task says what a specialist must do. A fault says what differs from the agreement.

And the fourth is a question with a time limit. Use it when nobody can estimate a story. For example, "Can the form read the room list?" You get one day, and a clear result: yes, no, or "it costs this much". Then you estimate again.

### Nine out of twenty-one

**MARK:** Let me show you why small slices pay.

Our team wanted callers to choose their room from a list of one thousand nine hundred. The first slice used one building, with sixty rooms.

On the first day, twenty-one people used it. Nine of them wrote, "Do not know."

Were they careless? No. The number on the door wasn't the number in the list.

So the team stopped the last slice, and compared the door numbers with the list, for all the buildings. With one large story, they'd have found that at go-live. In every building at once. With an audience.

## Part 6 (147 words, about 1.0 min)
### Keep the big picture

**MARK:** Small slices have one danger. After thirty of them, nobody remembers the aim.

So keep the original large story as the parent item, with its "so that" sentence. In Jira, that's an epic. In Azure Boards, it's usually a feature or an epic. Look at it once in each period of work, and ask whether the slices that are left still serve it.

And be ready to close it early. If callers already report eighty per cent of their faults online, and nobody asks for the photo, let the last slices go. That isn't failure. That's success with time left over.

Before a story enters the next period of work, read it aloud. Who can do something new when it's finished? Can we show it in five minutes, on a real screen? And would the owner notice if we left it out? If not, leave it out.

## Part 7 (124 words, about 0.8 min)
### Tomorrow morning

**MARK:** Tomorrow morning, look for the oldest item in your list that's "nearly finished". You know the one. It has its own chair by now.

Ask one question. What could one person use by Friday?

Make that the first slice. Write one normal example, one edge, and one refused. And if there's a danger in it, that goes in first, not later.

### Close

**MARK:** Ninety per cent finished isn't a number. It's a feeling. One building that works on Friday is a fact.

The eight slices, the five cuts, and a checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The team and its sixteen days were invented. Check the emergency number for your own country, and test the form on your own release.
