# Each Reader Sees Only Their Sites: Row-Level Security You Can Prove: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DAX = "dax"; SQL = "sequel"; "SQLite" = "sequel light". Read at about 150 words a minute.

Spoken words: 1471. Estimated runtime at 150 wpm: 9:48 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)

### Hook

**NARRATION:** Six hundred jobs, at six sites, in one report. A manager in the north should see four hundred and fifty of them today. On the first of December, the same person should see two hundred and fifty.

Can you prove that both numbers will be right?

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. All the people, sites and figures are invented.

You'll learn how to give one Power BI report to many readers, how to keep the list of who sees what, and how to prove that it works.

## Part 2 (252 words, about 1.7 min)

### Eight copies of one report

**ADA:** The easy way to separate data is one report for each region. It works until the eighth copy, when a correction reaches seven of them.

Row-level security keeps one report and one model. Power BI adds a filter to every query, based on the person who signs in.

A sign-in leads to the list, the list leads to the sites, and the sites lead to the jobs.

The rule itself is short. The hard part is the list of who may see what, and the proof.

### Write it as people say it

**ADA:** Nobody says, "She may see sites N one, N two and N three." People say, "She runs the north."

So keep the list in that form. Each line has a reader, a scope and a value. The scope is everything, one region, or one site. And each line has a start date and, if you know it, an end date.

Look at what the dates give you. Our northern manager covers one more site, S one, during November. That line ends on the thirtieth, by itself. Nobody has to remember it.

And if a new site opens in the north, the regional manager sees it with no change to the list.

Give the list an owner outside the report team. The people who decide access should confirm it, for example every three months.

One warning. Use the sign-in name, not the email address. They're often the same, but not always. Somebody who changes surname may get a new sign-in name, and then sees an empty report.

## Part 3 (290 words, about 1.9 min)

### From sentences to rows

**ADA:** Power BI needs a simpler form: one row for each reader and each site. The nightly load can build it, from the lines that are valid that day. The article has the SQL.

Some readers match a site twice, once through the region and once directly. The query must keep only one row.

Then search for rules that do nothing. If somebody types the region as "Nort", there's no error message. There's only a reader with an empty page.

The same check finds a new site that nobody local can see. It leaves out readers who see everything. Otherwise, head office would hide the gap. In our test, the check found both: the wrong spelling, and the new site.

We tested both queries in SQLite, with invented data. On your own database, adapt the date handling.

### One role, two rules

**ADA:** In the model, create one role for all readers. It has two rules.

The first sits on the small table of sites. It keeps only the sites listed for the person who signed in. The normal relationship then carries that filter to the jobs.

The second sits on the access table itself. Without it, a reader could see the whole list of who sees what. Hiding that table isn't enough.

**CHALLENGER:** Wouldn't one role for each region be clearer?

**ADA:** It looks clearer, but roles add up. If a person is in two roles, they see the rows of both. A role that shows nothing doesn't block a role that shows everything.

So use one role, and let the list do the work. A person who isn't on the list sees nothing. That's the safe direction for a mistake.

The formulas weren't run against a live Power BI tenant, so test them before you use them.

## Part 4 (301 words, about 2.0 min)

### Who isn't filtered

**ADA:** Now a point that surprises many teams. Row-level security works for people who can only read.

Anybody who can edit the model sees all the rows, whatever your list says.

A person who opens the app is filtered. A Viewer in the workspace is filtered too. But an Admin, a Member or a Contributor isn't. And a person with write permission on the model isn't filtered either.

So keep edit rights for the report team, and take write permission away from readers.

After you publish, add a security group of readers to the role. A Microsoft 365 group can't be used there. Take care with guests from another organisation. Microsoft says that a security group with guests may not work as expected, and advises adding them to the role directly.

### What the filter can't do

**ADA:** The filter works on rows. It doesn't hide a column, such as an hourly rate. That needs object-level security, or a separate model.

It also can't show a total for all sites, because the other rows are gone. You could add a small summary table. But check that nobody can work out one site from it. With two sites, anybody can subtract.

Measures that switch to another date relationship can fail when this security is active. A second date table avoids that.

One more case for your technical team. If an application shows the report with a technical account, that application must pass on the identity of the reader itself.

And there's a delay. In an import model, the access list is a copy. If you remove a person from the list, nothing changes until the load and the refresh have run.

So a leaver keeps the old rows until then. For an urgent removal, disable the account, or take the person out of the group first. Then update the list.

## Part 5 (253 words, about 1.7 min)

### Calculate before you look

**ADA:** Now the proof. "It looks right" isn't a test. Calculate the expected answer outside Power BI first, and then compare.

Here's our invented result for the sixteenth of November. Head office sees all six hundred jobs.

The north, with cover for one more site, sees four hundred and fifty. When the cover ends, that falls to two hundred and fifty. So site S one must have two hundred jobs.

The south has three sites, and three hundred and fifty jobs. That reader has two rules for the same site. If the answer is four hundred and forty, the site was counted twice.

A reader with one site, N two, sees eighty.

And the person whose access ended in October sees zero. That's a good test. It's easy to check what people can see. Remember to check what they can't.

### Real people, real accounts

**CHALLENGER:** Power BI has a button to test a role. Isn't that enough?

**ADA:** It's useful for a first look. But Microsoft warns that it uses your own identity for rules like this one. So it can't show you what another person sees.

Put two cards on a test page. One shows who Power BI thinks you are. The other counts the jobs you can see. Ask two or three real readers to open the page, and note both cards. If the name or the number is a surprise, you've learned something before your readers did.

If your readers include guests, always test with one of them. Their sign-in name can arrive in a different form.

## Part 6 (146 words, about 1.0 min)

### Six readers worth having

**ADA:** Which people should you test? Choose the ones who can show you different mistakes.

One who sees everything, so the total equals the source. One with a region. One with a single site. One with two overlapping rules.

Then two who must see nothing. One whose access ended yesterday, and one who's in the role but not on the list.

Repeat the test after every change of the model, not only after a change of security. A new table with no link to the sites shows all its rows to everybody. Nobody touched the security, and yet there's a hole in it.

The list needs a small routine too. The check for rules that match nothing runs every night. And leavers come out of the group on their last day.

Save the date, the readers and the results. One day, somebody will ask how you know.

## Part 7 (131 words, about 0.9 min)

### Tomorrow morning

**ADA:** Tomorrow morning, open the workspace of one report that uses this security. Read the list of people with access.

Is any normal reader an Admin, a Member or a Contributor? If so, that person sees every row. Correct that first, because no rule in the model can repair it.

Then choose one reader. Calculate the number of jobs that person should see, and ask them what they get.

### Close

**ADA:** Row-level security is a promise to every site. A test sheet shows that you kept it.

The article on the SCAITECHS website has the access table, the queries, the rules, and a checklist for the routine after go-live.

**NARRATION:** Thanks for watching. The readers, sites and jobs were invented. Test the rules with real accounts in your own tenant before you share a report.
