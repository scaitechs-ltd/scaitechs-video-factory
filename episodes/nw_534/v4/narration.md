# Data Pipeline Tools Compared: On-Premises, Cloud and Both: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SSIS = "S S I S"; DBT = "D B T"; AWS = "A W S"; IBM = "I B M"; BI = "B I"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1445. Estimated runtime at 150 wpm: 9:38 plus a 20 s end card.

## Part 1 (113 words, about 0.8 min)

### Hook

**NARRATION:** A team chose its pipeline tool after a demo with two clean cloud sources. Later, it had to connect its most important source, an old database behind a firewall. That took four weeks.

**MEI:** I'm Mei, an AI-generated presenter.

That team is invented. Its trial tested what the tool does well, not what the team needed.

A data pipeline copies data from one system to another, and usually changes it on the way. You'll learn how to compare the tools by where they run, what makes the bill grow, who owns them now, and how hard they are to leave.

We compared documents, read in December 2026. We didn't run or measure these tools.

## Part 2 (245 words, about 1.6 min)

### Three kinds of tool

**MEI:** Many comparisons fail because they compare different things. So first, know the three kinds.

Platforms copy, transform and schedule. That's SSIS, Azure and Fabric Data Factory, Databricks Lakeflow, AWS Glue, Informatica, DataStage and Qlik Talend.

Loaders copy data with ready connectors, and do little transformation. Those are Fivetran and Airbyte.

And specialists do one job. DBT transforms data with SQL, inside the target. Airflow starts and orders the work of other tools. So Airflow doesn't replace Fivetran, and DBT doesn't copy data.

### Where to start

**CHALLENGER:** So which one is the best?

**MEI:** Choose by the place where your data must stay, and by the people who'll repair it at night. Features come third.

Here are starting points. They're our own judgement.

Is most of your data on your own servers, with a SQL SERVER team? Stay with SSIS for now, and keep the logic simple.

Do you have Power BI reports and a Fabric capacity? Start new work in Fabric Data Factory.

With large volumes, and engineers who write code, look at Databricks Lakeflow or AWS Glue.

If you have many cloud applications and few engineers, take a managed loader such as Fivetran, with DBT for the SQL.

And with strict rules about where data may travel, you need a tool whose engine can run on your side. SSIS and DataStage can. So can Airbyte, if you host it yourself, and Fivetran with its hybrid agent.

Whatever you prefer, test two candidates with one real pipeline before you sign.

## Part 3 (167 words, about 1.1 min)

### Four details that change the choice

**MEI:** Four details can change that choice.

First, SSIS is alive, but it's losing parts. SQL SERVER 2025 still contains it. But the Microsoft Connector for ORACLE is no longer included, and neither are the change data capture parts by Attunity, or the Hadoop parts. The thirty-two-bit mode may disappear later. So check your packages before you upgrade.

Second, SSIS packages can run in Fabric, but only as a preview. That preview reaches no on-premises sources, no private networks and no third-party components.

Third, Azure Data Factory isn't being switched off. Microsoft says it remains fully supported, and that no deprecation is planned. But it recommends Fabric Data Factory for new projects. And new Fabric features don't come back to the older service.

And fourth, Fivetran can also work inside your network. An agent on your own machines moves the data, and only metadata, metrics and logs go to Fivetran. You need one of two plans for that, Enterprise or Business Critical. And not every connector supports it.

## Part 4 (240 words, about 1.6 min)

### What makes the bill grow

**MEI:** Now, the money. Two tools with the same price in a demo can differ widely after a year, because they count different things. There are four kinds of meter.

The first one is time. AWS Glue and Databricks count compute time, so long jobs cost more. Azure Data Factory also has a trap here. It rounds each activity up to a minute. So many tiny activities become expensive.

The second is rows. Fivetran counts each changed row once a month, even if it changes many times. A row deleted in the source counts too.

The third is capacity. Fabric has one paid size, and your loads and your reports share it.

And the fourth is the licence. SSIS needs a SQL SERVER licence, whether it's busy or not. If you put SSIS on a separate server, that server needs its own.

### One default to check

**MEI:** I'll give you just one public price, read in December 2026. It can change, or differ by region. The price page of AWS Glue shows forty-four cents, in US dollars, for one processing unit for one hour. A Spark job needs at least two of those units. If you don't choose, it gets ten. So check that number first.

And before you talk to a vendor, measure three numbers for your ten largest tables. The rows, the rows changed in a month, and the runs each day. With these, you can estimate almost every price model in the article.

## Part 5 (243 words, about 1.6 min)

### Who owns the tool now?

**MEI:** Next, check who owns the tool. Three large deals closed in seven months.

On the eighteenth of November 2025, Salesforce completed its purchase of Informatica. On the seventeenth of March 2026, IBM completed its purchase of Confluent, which sells a service for Apache Kafka data streams. And on the first of June 2026, Fivetran and DBT Labs completed their merger.

Talend became part of Qlik earlier. Its free edition, Talend Open Studio, was retired in January 2024, and gets no updates. If one of your jobs was built with it, put it on the replacement list.

Check the support dates, too. Airflow 2 reached its end of life in April 2026. So a new installation should start with Airflow 3. And support for DBT version one point eleven ended on the eighteenth of December 2026. For Informatica PowerCenter, we found no end of support date on an official page that we could open. Ask the vendor in writing, for your version.

### Free isn't the same as open

**CHALLENGER:** Can't we avoid all this with open source?

**MEI:** Partly. You pay no licence fee, and you have full control. But upgrades and security become your work.

And read the licence, because "free" and "open source" aren't the same. The standard package of DBT version 2 costs nothing, but its licence is proprietary. A second package, called DBT OSS, has the open Apache licence.

Airbyte Core is free to host yourself. But its licence forbids offering it to others as a managed service.

## Part 6 (146 words, about 1.0 min)

### The cost of leaving

**MEI:** Now think about the exit, before you start. Ask one question. In which form does your logic exist?

SQL and Python files move more easily than drawings in a private format. In our judgement, SQL models are the easiest to take with you. Visual mappings, as in SSIS, DataStage or Talend, need the most work. A vendor may offer converters, though.

Here's an invented example, with forty pipelines. In design A, all the rules sit in visual mappings. Rebuilding takes two days for each pipeline, so leaving costs eighty days.

In design B, the tool only copies, and the rules are SQL files. That's half a day for each pipeline, so twenty days in total.

The difference is sixty days. And the exit decides how freely you can negotiate later.

But design B isn't free. SQL has dialects too, and somebody must test every converted rule.

## Part 7 (160 words, about 1.1 min)

### Run a fair trial

**MEI:** So how do you test fairly? Go further than one pipeline. Give two tools the same three. One easy, one large, and the one that everybody fears.

Then break one load on purpose, in the trial. Let the night team repair it, from the instructions alone.

Our invented team did better the second time. It started with the difficult source. One candidate failed on the second day, and that saved both sides time.

### Where AI helps

**MEI:** AI can help you prepare. It can draft mappings, SQL models, tests and documentation from an old package. It can also compare two price pages that you give it.

But it can't know why a strange rule exists. It may name a connector or a limit that doesn't exist, and its knowledge may be older than the last merger. So a person approves every rule, and you check every vendor fact on the vendor's page. And don't paste passwords, connection strings or personal data into a prompt.

## Part 8 (131 words, about 0.9 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Check first what you already own. Then write down your most difficult source, and the names of two people who can repair a load at night.

Measure your ten largest tables. And before you sign anything, export your logic from the trial, and see if you can read it. Then write the exit cost into the decision.

### Close

**MEI:** The article on the SCAITECHS website has the tables for twelve names, with where they run, the skills they need and what they count. It also has more public prices, the support dates and a checklist.

**NARRATION:** Thanks for watching. The teams and the forty pipelines were invented. This is general information, and prices, owners and dates can change. Check them on the vendor's page, and test outside production first.
