# Microsoft Fabric Capacity: How to See That It Is Too Small or Too Big: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; KQL = "K Q L"; UTC = "U T C". Read at about 150 words a minute.

Spoken words: 1558. Estimated runtime at 150 wpm: 10:23 plus a 20 s end card.

## Part 1 (106 words, about 0.7 min)

### Hook

**NARRATION:** One report needs forty seconds, so the team doubles its Fabric capacity. The next day, the report still needs forty seconds.

**MEI:** I'm Mei, an AI-generated presenter.

That team is invented. It bought more power, but power wasn't the problem.

You'll learn which numbers show that a Microsoft Fabric capacity is too small or too big, what the thresholds really mean, and how to measure for two weeks before you change the size.

This is about F sizes, the ones you buy in Azure. We read Microsoft's pages on the twenty-sixth of December 2026, and we didn't run a capacity for this. Microsoft may change its policy.

## Part 2 (150 words, about 1.0 min)

### Not the highest peak

**MEI:** Don't judge a capacity by its highest peak. Fabric is built to go above a hundred percent for a short time.

To see why, you need a few words. Computing power is measured in capacity units. An F sixteen has sixteen of them. So in one day, it can supply three hundred and eighty-four capacity unit hours.

Bursting means that a job may use more power than you bought, so that it finishes sooner.

Smoothing means that Fabric doesn't book that use at once. Background work, such as a refresh, is spread over the next twenty-four hours. A click in a report is spread over five to sixty-four minutes.

So a heavy job at two in the morning still takes a share of your capacity at two in the afternoon.

And what doesn't fit becomes a debt. It moves into the next time slot, and quiet minutes pay it back.

## Part 3 (257 words, about 1.7 min)

### Three thresholds

**MEI:** Fabric measures how much of the coming capacity is already used. When it's too much, Fabric slows down or refuses new work. That's called throttling, and it has three stages.

When the next ten minutes are used up, new clicks in reports wait twenty seconds. When the next sixty minutes are used up, reports refuse new queries, but refreshes still start. And when the next twenty-four hours are used up, refreshes are refused too.

Work that already runs isn't stopped. And some services behave differently. Real-Time Intelligence, for example, skips the twenty-second stage.

**CHALLENGER:** So at a hundred and ten percent, my users are in trouble at once?

**MEI:** No. If the smoothed use is a hundred and ten percent, you borrow ten percent of each minute. You need about a hundred minutes to use up the next ten. At two hundred percent, ten minutes are enough. So the length of a peak matters as much as its height.

### The quiet chart

**MEI:** But a quiet chart can also hide a problem. There's a paid safety net, called capacity overage. With it, Fabric bills the excess, instead of slowing your users.

For new capacities, Microsoft now switches it on by default. The limit is twenty-five percent of the daily capacity unit hours. And it costs three times the pay-as-you-go rate.

On an F sixteen, at pay-as-you-go prices, a day at that limit can cost seventy-five percent more. The real charge can even go above the limit, because Fabric checks it only at intervals. So look at this setting before you read any chart.

## Part 4 (289 words, about 1.9 min)

### Fourteen days

**MEI:** Now you can measure. "Is F sixteen enough?" has no answer. "Was F sixteen enough from the twentieth to the third?" has one.

The tool is the Microsoft Fabric Capacity Metrics app. It shows fourteen days of compute, so two weeks fit well. Include a month end.

On day one, install the app. You must be a capacity administrator, with a Power BI Pro or Premium Per User licence, or a trial. Put the app in a workspace with a Pro licence, so that it isn't throttled itself. And write down the size, and the settings for overage and surge protection.

Then collect data, and change nothing.

On day fourteen, write down six numbers. The highest value of each throttling chart. The number of days with a delay or a rejection. The time when the debt returns to zero. The share of background work in the busiest hour. The ten most expensive items. And the billed overage.

Be careful if you pause your capacity. At a pause, Fabric books all the remaining use at once. So a harmless pause can look like a disaster. Use the filter for paused events.

### An alarm before the limit

**MEI:** The app sends no alerts. But in the Real-Time hub, on a paid capacity, you can set one. As a first setting, we suggest eighty percent for the interactive delay, and seventy percent for the background value. Adjust them after two weeks. And send the message to a team, not to one person.

Do you want a longer history? Then store Fabric's capacity events, and start early, because the past isn't filled in. That storage uses some capacity too. The article has a query for the stored events. It only reads. We didn't run it, so test it first.

## Part 5 (213 words, about 1.4 min)

### Too small, or just one heavy load?

**MEI:** Let's read a result. In this invented example, a team has an F sixteen, with overage switched off. By noon, the reports are slow.

The night load uses two hundred and forty capacity unit hours. Spread over the day, that's sixty-two and a half percent of every minute. At the busiest time, the reports add forty-seven and a half. Together, that's a hundred and ten percent.

**CHALLENGER:** Then they need the next size up, don't they?

**MEI:** They could buy it. An F thirty-two solves the problem, at twice the capacity, every month.

But first, they look at the load. It copies complete tables each night, although few rows change. When it copies only the changed rows, it needs half. The busiest time falls to about seventy-nine percent, on the same size.

### Three patterns

**MEI:** So what does "too small" look like? Users are delayed on several normal days. The debt is still there the next morning. And background use stays near the limit. Even then, optimise first, and grow after that.

About right means short peaks above a hundred percent, no rejections, and a reserve for the month end.

And too big? The peaks of all three values stay under forty percent, also at the month end. That forty is our starting point, not a Microsoft limit.

## Part 6 (101 words, about 0.7 min)

### Other repairs

**MEI:** There are other repairs, besides optimising and a larger size. You can move work to a second capacity, when one group disturbs all the others.

Surge protection refuses new background jobs earlier, to keep room for people. It isn't a guarantee. If nearly all your use is background work, Microsoft says that it may not help.

Overage fits peaks that are rare and short. Microsoft's guidance is to keep its limit under one third of your daily capacity unit hours. At that point, you pay about the same as for the next size.

The article compares seven options in a table.

## Part 7 (260 words, about 1.7 min)

### Before you go smaller

**MEI:** Now the other direction. Before you go one size down, check four things, because the size isn't only about speed.

First, memory. One semantic model may use up to twenty-five gigabytes on an F sixty-four, but only ten on an F thirty-two, and five on an F sixteen. And a refresh can need more than twice the memory of the model.

Second, licences. From F sixty-four, people with the Viewer role can read Power BI content with a free licence. Below that, each of them needs a paid one. This can cost more than you save.

Third, overage. If it's on, a size that's too small can add a large charge. So lower the limit, or switch it off, before you test. But remember, without overage, Fabric slows your users instead.

Fourth, hidden demand. If users were rejected during the test, their work is missing in your numbers.

One size down roughly doubles every percentage. And change the size at a quiet time. If you cross the line between F two fifty-six and F five twelve, in either direction, running jobs can be cancelled.

### Pause and reserve

**CHALLENGER:** Can't I just pause it every evening?

**MEI:** You can, but there are surprises. While it's paused, the content can be unavailable, and you still pay for storage. And use that's still spread over the coming hours is billed at once, when you pause. So don't run the largest job just before it.

A reservation doesn't wait, either. Reserved hours that you don't use are lost. So measure, repair, choose the size, and only then reserve it.

## Part 8 (182 words, about 1.2 min)

### What AI can't see

**MEI:** AI can explain a chart, or group the most expensive items. Give it an export without the names of users. But it can't see the work that people gave up. And it shouldn't resize or pause anything alone.

### What to do tomorrow

**MEI:** What can you do tomorrow? Look up two settings, overage and surge protection. Install the app, and set an alert. Then choose two weeks with a month end, and change nothing until they're over.

And when somebody says that a report is slow, ask one question first. Was there a throttling event at that minute? In our first story, there wasn't. The page had too many visuals and a heavy measure. So the team went back to the old size, and looked at the page.

### Close

**MEI:** The article on the SCAITECHS website has the three patterns, the plan for fourteen days, the query, the table of repairs, and a checklist for the day you change the size.

**NARRATION:** Thanks for watching. The teams and their figures were invented. This is general information. Test every change outside production first, and check Microsoft's current pages before you decide.
