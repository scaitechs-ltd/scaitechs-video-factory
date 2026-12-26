# On-Premises, Cloud or Both: How the Place Changes the ETL or ELT Answer: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; ETL = "E T L"; ELT = "E L T"; AWS = "A W S"; IBM = "I B M"; UTC = "U T C"; CSV = "C S V". Read at about 150 words a minute.

Spoken words: 1460. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (95 words, about 0.6 min)

### Hook

**NARRATION:** Every night, a job copies forty gigabytes from the cloud back to an old application. The application needs one small summary.

**MEI:** I'm Mei, an AI-generated presenter.

That job is invented, and we'll calculate later what it costs. The same load can be cheap in one place, and slow, costly or forbidden in another.

You'll learn one rule for choosing where to transform your data, how to calculate the line, and what to ask the security team.

Prices and laws in this film are as we read them on the twenty-fifth and twenty-sixth of December 2026.

## Part 2 (205 words, about 1.4 min)

### Reduce before the border

**MEI:** ETL changes the data in a separate engine, before loading. ELT loads first, and lets the target do the work. When both ends are in one place, power and skills decide.

But often there's a border between them. A border can be a slow line, a charge for each gigabyte, a security zone, or a country.

Then use one rule. Reduce the data before the border, and do the heavy work where the reduced data lands.

So the answer is often both. A small ETL step at the source chooses the rows and columns, and removes personal data. Then the target joins, keeps history and calculates totals. That's ELT.

### Five situations

**MEI:** Let's go through five situations.

From on-premises to on-premises, use ELT if the target has free power. If it doesn't, use ETL.

From on-premises to the cloud, start with a small ETL step, then ELT.

Inside one cloud region, start with ELT, and watch the bill for the computing.

From the cloud back to on-premises, transform in the cloud, then load. Outgoing data is charged.

And from one cloud to another, reduce in the first, and do the rest in the second.

That's a first proposal. A rule of your security team can overrule every line.

## Part 3 (152 words, about 1.0 min)

### Calculate the line

**MEI:** A fast engine behind a slow line is a slow engine. So calculate the line before you choose the tool.

Microsoft publishes a table of copy times. These are calculated values, not promises. A hundred gigabytes take four point six hours at fifty megabits per second. At a hundred megabits, it's two point three hours. At one gigabit, it's about nought point two hours.

And your line also carries backups, calls and users.

**CHALLENGER:** We have a hundred-megabit line. Isn't that a hundred megabytes each second?

**MEI:** No. Network speed is counted in bits, and files in bytes. One byte has eight bits. So your line moves at most about twelve and a half megabytes each second.

Measure at the hour when the load will run. If it doesn't fit into the night, change one thing at a time. Send only the changes. Send fewer columns. Compress. And only then, buy a faster line.

## Part 4 (228 words, about 1.5 min)

### Follow the outgoing data

**MEI:** Now the bill. Moving data into Azure or AWS from outside is free of transfer charges, according to their pages. Moving it out normally costs money. That's called egress. Both list a hundred gigabytes free each month, for data that goes out to the internet. Your contract may differ.

Three flows bring surprising bills. A report that pulls full tables from the cloud each morning. A round trip, where data goes up, is transformed, and comes back in full. And storage in one region, with the computing in another.

So let's calculate our invented job. Forty gigabytes each night makes twelve hundred in thirty nights. After the free hundred, eleven hundred remain. The Azure list price in our example is eight point seven cents for each gigabyte. That's the first paid step, for data that leaves from North America or Europe, on Microsoft's own network. So it's about ninety-six dollars a month.

**CHALLENGER:** Ninety-six dollars? Is that really worth a project?

**MEI:** The money is small here. But at a hundred megabits, the copy also takes about fifty-five minutes, every night. That lost hour is often the larger cost. And with ten such tables, both grow.

The fix is simple. The warehouse calculates the summary first. Then the job sends two gigabytes, in about three minutes. That's sixty gigabytes in a month, below the free amount, if nothing else leaves.

## Part 5 (108 words, about 0.7 min)

### Leaving isn't daily traffic

**MEI:** You may have heard that these charges end in the European Union in 2027. That's only half of the story.

The European Data Act treats two cases differently. If you change provider, switching charges are no longer allowed from the twelfth of January 2027. But if you use two providers side by side, they may still charge for outgoing data, though only to pass on their real costs.

So that date doesn't make daily loads free. A proposal to amend parts of the law was still listed as ongoing, in the copy that we read. Check its state, and ask a legal adviser what applies to your contract.

## Part 6 (218 words, about 1.5 min)

### Two questions for security

**MEI:** Ask the security team two questions early.

First, who opens the connection? Hybrid tools usually place a small agent inside your network. The agent calls out, and nothing calls in. Microsoft's integration runtime and its data gateway both work this way. But somebody must update them. For the gateway, Microsoft supports only the last six monthly releases.

And before you install one, remember what it is. An agent is a key to your database. It holds or uses the passwords of your sources. So give it an account that can only read the tables you need. Put it on its own server, and limit the addresses that it may call. Never put it on a developer's laptop.

Second, what may cross? With pure ELT, everything that you extract lands raw in the target, including names and telephone numbers. If they may not go there, remove or mask them before the border.

**CHALLENGER:** We replace each name with a code. Is that enough?

**MEI:** Often not. If a key or a list can lead back to the person, treat the data as personal.

And ask where the support staff of a service work. United Kingdom guidance explains that giving a separate organisation outside the country access to personal information can count as a transfer. So let your data protection adviser decide.

## Part 7 (169 words, about 1.1 min)

### Push the work down

**MEI:** There's another way to send less. It's called pushdown. The tool turns your steps into a query, and a database runs them. If that's the source, only the result travels.

Power Query calls this query folding. It can be full, partial or missing, and a CSV or Excel file can't fold at all. IBM DataStage has an ELT run mode, and its compile log shows what became a query. We read only the current cloud documentation for that, so check your own version. And in any tool with a query box, you can write the filter yourself. The article has a small example, which we didn't run.

But one step can stop the folding. So put filters and column choices first, and special functions last. Then look at the query that the database really received, not only at the drawing in the tool.

Pushdown has a price too. The source does more work. If it's a live application, agree the hour with its owner, or read from a copy.

## Part 8 (161 words, about 1.1 min)

### One memory for two places

**MEI:** A hybrid design has two logs, two clocks and two teams. Four habits keep them together.

Give each run one number, and write it on both sides. Store times in UTC. Keep the extracted file until the target confirms the counts. Protect that file like the source, and delete it on a fixed date. And for important loads, run two agents, and patch them on different days.

And plan the cost. In Azure Data Factory, your own runtime isn't free just because the server is yours. Microsoft bills the activities that run on it too, and rounds each one up to a full minute.

AI can list your flows, estimate transfer times, and suggest filters. But it can mix up bits and bytes, or quote an old price, so check each figure. And it can't tell you whether data may leave a country. Don't give it passwords, network drawings or real records, unless your organisation has approved that tool for them.

## Part 9 (124 words, about 0.8 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Take one flow, and write one line. The source, the target, and every border between them. The gigabytes in each run, and the line speed that you measured. The gigabytes that leave each month, with today's price. And the fields that may not cross.

Then measure one real week before you move the next flow.

### Close

**MEI:** So before you ask which tool, ask where the border is.

The article on the SCAITECHS website has the matrix, the cost example, the tools with their limits, and a checklist for one meeting.

**NARRATION:** Thanks for watching. The job and its volumes were invented. This is general information, not legal advice. Prices change, so check today's list, and test every flow outside production first.
