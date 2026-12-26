# The Ontology Explained With a Simple Asset Example: narration

Presenter: Ada (AI-generated presenter, labelled on screen).

## Part 1 (458 words)

**ADA:** Two different pumps had the same number, and a team used that number as the key.

Site North had a pump P-101, and so did site South. The number was unique only inside each site. Nobody had asked the site teams. The pumps, sites and jobs here are invented.

I'm Ada, an AI-generated presenter. In Palantir Foundry, the ontology turns tables into things that people know. I'll show you how with one pump, four words and three checks.

SCAITECHS is independent and not a partner of Palantir. The product facts come from the vendor's documentation, read in December 2026.

A planner asks which open jobs a pump has, and who is on them. The answer sits in three tables. The planner thinks about a pump, not about joins. Nobody has ever walked into a plant room to inspect a join.

So learn four words. An object is one real thing, such as pump P-101. A property is one fact about it, for example, its status is running. A link is a relation, so the pump has work order 5001. An action is a controlled change, such as assigning a technician. If you know tables, think of a row, a column and a join. The action has no simple twin in a table.

Now the three checks, before you build the first object.

First, put the keys right. A key should be unique and stay the same at each build. If it changes, user edits can be lost and links can disappear. So don't use a row number or a random value. For our two pumps, the team joined the site code and the number into one key.

Second, write down the meaning and name an owner. Does "closed" mean that the work is done, or that the cost is approved? Our advice is one named person for each object type. That person decides what it means.

Third, decide who approves an action. Ask where the change is saved. Is it in Foundry only, or is it also sent to the maintenance system? If you want a second person to say yes, ask the supplier how. We found no such step for a normal action in the three pages we read. We can't confirm that no such function exists. If you design one yourself, test it, and keep a record of who approved what.

You may not need any of this. For one maintenance system and only reports, a good star schema may be enough.

Whatever you choose, keep the mapping, the meanings and the approval rules in your own documents.

This is general information, not advice for your own project. Products change, so check the vendor's current pages. The sources are in the article on the SCAITECHS website.
