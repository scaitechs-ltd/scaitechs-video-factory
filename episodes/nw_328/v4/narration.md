# One Work Item, One Picture: Azure DevOps, SharePoint and Teams: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks". Read at about 150 words a minute.

Spoken words: 546. Estimated runtime at 150 wpm: 3:38 plus a 20 s end card.

## Part 1 (121 words, about 0.8 min)

### Hook

**NARRATION:** Monday morning. The board says twelve items are late. The planning workbook says seven. And the weekly slide says nine. Everybody worked carefully. So who's right?

**ADA:** I'm Ada, an AI-generated presenter. That team is an invented example. SCAITECHS is independent, and isn't affiliated with Microsoft.

Here's the message. Make the work item the anchor, and let everything else point to it.

### One number

**ADA:** A work item is one record in Azure Boards: a task, a story or a fault. Its title can change. Its number doesn't.

So the status lives in the work item, and nowhere else. Documents stay in SharePoint. Conversation stays in Teams. And when you decide something, write one sentence in the work item, with a link to the thread.

## Part 2 (196 words, about 1.3 min)

### Link the documents

**ADA:** Now, documents. If a document is still changing, link to it. A link gives you one current version, and it keeps the SharePoint permissions. Attach a file when it's evidence that must not change, like a signed form.

But links have weak points. A link can break when the file moves. And private and shared channels have their own SharePoint site, so colleagues outside the channel may see "no access". Ask somebody outside your team to test the link.

### Turn messages into work

**ADA:** Next, Teams. With the Azure Boards app, you can open the menu of a channel message, and create a work item from it. The item keeps a link back to the conversation.

Read the text before you save. A whole project may see it, so take out names and private details that the work doesn't need.

And know the limits. The app works with the cloud version of Azure DevOps, not with your own server. Its notices go to channels, not to private chats.

One more check. In May 2026, Microsoft retired the Office 365 connectors in Teams. If an old connector posted your build or ticket messages, it needs a new route through the Workflows app.

## Part 3 (229 words, about 1.5 min)

### Keep the rules small

**ADA:** Then automate a few small steps. For example, when an item is blocked, post once in the channel, with the owner's name. Don't post every change. A channel with eighty notices a day is a channel that nobody reads.

Give every rule an owner, and run it under a service account. Otherwise, it can stop when the person who built it leaves.

### One dashboard

**ADA:** Now you can build the dashboard. Start with the simple dashboard widgets, and move to Power BI only when they can't answer your question. Show a few numbers, and let every number open the list behind it.

Be careful about who can see the totals. Microsoft's own pages don't agree on whether area permissions apply in the reporting data. So test it with a restricted account. Until then, assume that every reader can see the whole project.

### Close

**ADA:** Is all this free? Not quite. You may already have the products, but check access levels, Power BI licences, and Power Automate licences on your own contract. And count the hours of the person who keeps the rules alive.

Start with one team, for one month, with just the links and the Teams app. Add the dashboard when the links are reliable. The full article is on the SCAITECHS website.

One number, one status, one picture.

**NARRATION:** This is general information, not advice. Test each step on your own system first.
