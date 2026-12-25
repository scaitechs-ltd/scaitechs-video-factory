# Teams Messages in a Cloud Database: Copy Less, Delete on Time: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks"; SQL SERVER reads as words ("sequel server"). Read at about 150 words a minute.

On-screen notes, with source and date beside the sentence: ICO, data protection and monitoring workers, published 3 October 2023, check for updates (regulator since 30 September 2026: the Information Commission). Microsoft Learn, read on 24 December 2026, for permissions, retention, metering and licences.

Spoken words: 596. Estimated runtime at 150 wpm: 3:58 plus a 20 s end card.

## Part 1 (86 words, about 0.6 min)

### Hook

**NARRATION:** A company copies the Teams chats of sixty people, just to test a search tool. Then somebody on the project finds a message about a colleague's illness, and tells a friend. Nobody had told the staff that a copy existed.

**ADA:** I'm Ada, an AI-generated presenter. That company is invented. SCAITECHS is independent, and isn't affiliated with Microsoft.

Can you copy Teams messages into a database? Yes, with supported tools. But here's the message: copy far less than you planned, and make the copy forget on time.

## Part 2 (268 words, about 1.8 min)

### Before the first export

**ADA:** Start with one sentence on paper. We store these messages, for this purpose, until this date, for these readers. If you can't finish it, stop there. Perhaps you only need the open tasks, or the decisions.

Remember, your colleagues' messages are personal data. A copy that lets a manager read or count what workers write may also be monitoring at work, even if nobody planned it that way.

In the UK, the regulator's guidance on monitoring workers, from October 2023, says that monitoring should be necessary and proportionate, and that workers are told about it in a way they understand. Check for updates. The European Union has its own data protection law, and individual countries can add rules for employment.

So bring in your data protection officer and, where they exist, the worker representatives, before you ask for any permission.

### The narrowest permission

**ADA:** Now choose the narrowest permission that works. For the knowledge of a team, that's usually an app installed in that one team. An owner or a member can accept it, within the limits that administrators set. But take care. It can read all the standard channels of that team, not only the ones you want. So tell everybody first, guests included.

The wide permissions cover the whole organisation, and an administrator must approve them for an app that runs without a user. With the one for all chats, the app can read the chats of the managing director, of Human Resources, and of the union representative. The permission has no filter. Copying everybody's chats is a compliance project. It needs a legal basis, senior approval and strong protection.

## Part 3 (123 words, about 0.8 min)

### A store that forgets

**ADA:** Next, build a store that forgets. Leave out names, mail addresses, reactions and pictures. The rest is still personal data. Put a deletion date in every row, and log who reads it.

Here's the trap. A retention policy in Microsoft Purview works inside Microsoft 365. It doesn't reach your database. There, your copy can live on for years.

So your store needs its own nightly deletion, a way to stop it during a legal hold, and backups that expire too. And if somebody corrects or deletes a message in Teams, your copy must follow.

The article has a small example for PostgreSQL. We ran it with a few invented rows, but not against a live Teams tenant. Test it on a copy first.

## Part 4 (119 words, about 0.8 min)

### The cost, and the close

**ADA:** And the cost? Since the twenty-fifth of August 2025, the Teams interfaces in Microsoft Graph are no longer metered. That doesn't mean the project is free. Microsoft's export page asks for a Teams licence for the users whose data are exported, and another Microsoft page still lists the export under higher plans. Get the answer in writing. The database costs money every month, too.

The five supported routes and a checklist are in the article on the SCAITECHS website.

A few named channels, a clear purpose, and an end date. That's a copy you can explain to everybody in it.

**NARRATION:** This is general information, not legal advice. Speak to your data protection adviser before you store the first message.
