# Maximo, CAFM and Foundry: Ways to Connect Them, Pros and Cons: narration

Presenter: Ada (AI-generated presenter, labelled on screen).

## Part 1 (461 words)

**ADA:** A team wrote a job status straight into the maintenance database, and the closing checks never ran.

The shortcut was fast, and the test looked good. But the application did not see the change. The job's history had no entry. The team is invented, and so are the pump and the jobs.

I'm Ada, an AI-generated presenter. Here are four rules for connecting a maintenance system, such as Maximo, to Palantir Foundry.

SCAITECHS is independent and not a partner of Palantir. The product facts are the vendors' own descriptions, read in December 2026.

First, choose the road for the job. There are four. Files are simple and easy to check, but always some hours old. A database link suits large volumes, but only for reading. An API is a door for programs, and the application's rules and rights normally apply. Events bring fast news of a change, but there are more parts to watch. Many teams mix them. They use a bulk load for history, then events or an API for the changes.

Second, give every record one master. The master is the system where a value may be changed. All the others hold a copy. For our pump, the maintenance system owns the location and the job status. The sensor system owns the temperature. Foundry owns the risk score, because it is calculated there. Without this rule, two people correct the same pump in two places. Both are sure, and nobody knows which value is correct.

Third, write back only through the front door. Use the API, not the application's own tables. Give each request its own number, in case a message is sent twice. Mark the origin of each change, so it doesn't come back and start again. If an AI assistant suggests the change, let a person approve it. And a status on a screen does not prove that a pump is safe to work on. A competent person decides that on site.

Fourth, ask about licences before you build. One technical account can stand for many people. Suppliers often look at the people behind it. So the step from reading to writing back can change the bill. Read the licence guide for your own version, and ask each supplier in writing.

Another invented team took the calm route. They only read data for three months. Each morning, they compared the number of open jobs. They added one write-back action only after both sides had agreed for four weeks.

Sometimes the best link is no link. If nobody can say who will act differently, do not start.

This is general information, not legal advice or a licence opinion. Products, licences and rules change, so check the current pages. The sources are in the article on the SCAITECHS website.
