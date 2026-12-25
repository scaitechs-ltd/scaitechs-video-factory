# Jira to Azure DevOps: One Move, or Both Tools for a While: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks". Read at about 150 words a minute.

Spoken words: 579. Estimated runtime at 150 wpm: 3:52 plus a 20 s end card.

## Part 1 (131 words, about 0.9 min)

### Hook

**NARRATION:** In the evening, one item has a tidy description. By the next morning, that item has four hundred revisions. Nobody touched it. Two tools were correcting each other, all night long.

**ADA:** I'm Ada, an AI-generated presenter. That night is an invented example. SCAITECHS is independent, and isn't affiliated with Atlassian or Microsoft.

Here's the message. Between Jira and Azure DevOps, choose one clean move if you can. If you need both tools, give every field one owner.

### Move or sync?

**ADA:** So decide first. One move suits one team, or a few. Moving team by team suits a large group. A sync suits you when a partner must stay in the other tool.

But a sync is a system, not a setting. If the only reason is "people aren't ready", a training day costs less.

## Part 2 (235 words, about 1.6 min)

### What a move can't carry

**ADA:** Let's say you move. Item numbers change, so keep the old number with every item. Boards, filters, rules and permissions must be built again.

The history can be rebuilt in Azure DevOps, but it's never the original. If an auditor may need the original, keep it: a read-only site, or a complete export, with a named owner and an end date.

### Two ways to load

**ADA:** There are two main ways to load. The file import is quick, and needs no code. It takes up to a thousand items at a time, and new items always start in the first state. It suits open work with simple fields.

For comments, files or original dates, a program can load through the interface called the REST API. With a special permission, it can keep the original author and creation date of each item. Test the comments separately, because we found no Microsoft page that promises the same for them.

Be careful with that permission. The account can write in another person's name. If you also suppress the notifications, nobody is told. So give both permissions to one service account, for the trial and the load only. Let a named person approve it. Keep the log, and remove the permissions on the same day.

The article shows an example request. We wrote it from Microsoft's reference, and we haven't run it on a live system. So try it in a trial project first.

## Part 3 (213 words, about 1.4 min)

### Rules for a sync

**ADA:** And if both tools must live together for some months? Then agree five rules before you choose a product.

Number one. Each field has one owner. For example, Jira owns the state, and Azure DevOps owns the build information.

Number two. Each item stores the number of its twin.

Number three. The sync ignores changes made by its own account. That's what stops the endless circle.

Number four. Every failure alerts a named person, and a daily count compares both sides.

Number five. The sync has an end date.

A sync app reads and writes in both tools. So before the trial, ask the supplier where your data is stored, and which permissions the app needs. Show the answers to your security team.

### Close

**ADA:** Remember the cost, too. You may pay for two tools, for a sync app, and for days of mapping and testing.

And before you stop paying for Jira, compare both sides item by item. Export the history and the files, and test that somebody can open them without Jira. The full article is on the SCAITECHS website, with a mapping workbook for both directions.

One field, one owner, and one end date.

**NARRATION:** This is general information, not advice. Limits and permissions can change, so check them on your own system.
