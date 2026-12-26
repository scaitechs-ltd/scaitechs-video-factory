# The Ontology Explained With a Simple Asset Example: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks". Read at about 150 words a minute.

Spoken words: 1448. Estimated runtime at 150 wpm: 9:39 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)
### Hook

**NARRATION:** The maintenance system says the job is due on Thursday. The planner's new screen says Monday. Nobody has made a typing mistake. The screen is simply doing what somebody forgot to decide.

**ADA:** I'm Ada, an AI-generated presenter.

All the sites, pumps, jobs and people in this film are invented. We'll solve the case of the two dates on the way.

After ten minutes, you'll be able to explain what an ontology is in Palantir Foundry, with one pump. You'll know how to map your tables to it. And you'll know what to clean first, and what to ask.

## Part 2 (253 words, about 1.7 min)
### A question about a pump

**ADA:** A planner asks, "Which open jobs does this pump have, and who's on them?"

The answer sits in three tables.

An ontology, in Foundry, is a layer above the data. It shows the data as real things, and the relations between them. Palantir's documentation calls it an operational layer.

So let's draw it. Site North contains building B2. The building contains pump P-101. The pump has work order 5001. And the work order is assigned to technician T-17.

### Half of it is familiar

**ADA:** You need four words to read that drawing.

Each box is an object, one real thing. Each fact inside a box is a property. The pump's status is "running", for example. Each arrow is a link. And then there's the action, a controlled change. "Assign technician T-17" is an action.

You describe a type only once. A pump has a number, a name and a status. After that, every real pump is one object of that type.

**CHALLENGER:** That sounds like tables, rows and columns, with friendlier names.

**ADA:** For three of the four, that's a good way to think. The row is the object, the column is the property, and the join is the link.

The action is the new part. It has no simple twin in a table.

A word about the source. The product facts come from Palantir's own documentation, as we read it in December 2026. The product can change. SCAITECHS is independent, and is not a partner of Palantir. There's a public debate about Palantir and some public projects. We take no side.

## Part 3 (223 words, about 1.5 min)
### One page of mapping

**ADA:** Now the work. Our maintenance system has five tables. Sites, buildings, equipment, jobs and staff.

For each one, write a line on a page. Which table? Which key? Which type of object? Which properties? And which link?

The jobs table, for example, becomes the work order. Its key is the job number. Its properties are the status and the due date. And it links to the pump.

Then comes the equipment table. It holds pumps, but also fans and boilers. The documentation says that one data source can back only one object type. So you have a choice. Filter the pumps into their own data set first. Or create a wider type, called Asset.

Next, look for the columns that carry the links. The equipment table must hold the building number. The jobs table must hold the site, the equipment number and the technician. If they're missing, there's nothing to build the arrows from.

And technician names are personal data, on any platform. Load only what the planner needs, and decide who may see it.

### What does "closed" mean?

**ADA:** Add one more column to your page. The meaning.

Ask two colleagues what "closed" means. One may say that the work is done. The other may say that the cost is approved. Both are sure.

A mapping without that answer only moves the confusion to a nicer screen.

## Part 4 (217 words, about 1.4 min)
### Clean before you show

**ADA:** A friendly screen doesn't repair weak data. It shows the weakness to more people.

So start with the keys. The vendor's guide wants a key that's unique, and that stays the same at each build. If it changes, user edits can be lost, and links can disappear. A row number or a random value is a bad choice.

One invented team used the equipment number alone. Then they found a pump P-101 at site North, and another P-101 at site South. The number was unique only inside each site. So they joined the site code and the number into one key.

They also named an owner for the pump list. That's our advice for each object type, not a product rule. One named person decides what it means.

**CHALLENGER:** Would the system have told them about the duplicates?

**ADA:** It depends. In Foundry's newer object storage, repeated keys make the build fail. In the older one, the update can look successful, and still cause surprises.

So check before you load. Group the equipment by site and number, and list every pair that appears more than once. An empty list is what you want. The article has the query.

But a query can't find one real pump with two different numbers. For that, you need a person who knows the site.

## Part 5 (310 words, about 2.1 min)
### Two dates, one job

**ADA:** Now back to our two dates. On the new screen, a planner had changed the due date of a job to Monday. Later, somebody changed it to Thursday in the maintenance system. And the screen kept Monday.

That's the default in Foundry. A property that a user has edited keeps the user's value, even when the source changes later.

In the newer object storage, another setting lets the most recent value win. It needs a time stamp in the source. So choose for each data source, and write down why.

### Where does the change go?

**ADA:** Next, the button. A new job, 5002, has no technician yet. The planner picks one, and presses "assign". Where is that saved?

"Write back" can mean two things. The change is saved in Foundry only. Or it's also sent to the maintenance system. Ask which one is meant.

For the second kind, Foundry can call the other system through a webhook. That's an automatic message from one system to another.

**CHALLENGER:** And if one of the two systems fails in the middle?

**ADA:** With the type of webhook called "writeback", the outside system is called first. If that call fails, nothing changes in Foundry. But the opposite can still happen. The call succeeds, and then the change in Foundry fails. So plan a daily comparison of both sides.

### The second yes

**ADA:** Who may press the button? Foundry has conditions that must be true before an action is accepted. For example, the user belongs to the planners' group.

**CHALLENGER:** Can a supervisor approve it first?

**ADA:** We looked for that. We read three of the vendor's pages, on conditions, permissions and approvals. None describes a second person who approves a normal action. We can't confirm that no such function exists. So ask the supplier.

If you want one, design it. A separate "approve" action for supervisors, for example. Test it, and keep a record of who approved what, and when.

## Part 6 (212 words, about 1.4 min)
### Do you need it?

**ADA:** How does this compare with what you have? This is our own reading, not a statement by Palantir.

A star schema helps you to count and compare. "How many pump jobs were late last month?" The Foundry ontology helps you to see one thing, and act on it. "Show me this pump, and let me assign somebody." You may need both.

If you have one maintenance system and need only reports, a good star schema may be enough.

### Pack before you move in

**CHALLENGER:** What can we take with us, if we leave one day?

**ADA:** Ask that before you arrive. For the data, the vendor describes open formats, such as Parquet. Test a full export, with the keys. For user edits, there's a data set that joins the source and the edits. Check that all the edits are inside.

The definitions export as a file. But Palantir warns that its structure may change. And the export page doesn't say whether screens, functions or permissions are included. Plan as if you must rebuild those, and ask for the answer in writing. Ask for a written price too, for users, computing, storage, support and exit.

The best exit plan costs one folder. Keep the mapping, the meanings and the approval rules in your own documents. They're useful with any product.

## Part 7 (135 words, about 0.9 min)
### Tomorrow morning

**ADA:** Tomorrow morning, choose one word from your maintenance system. "Closed" is a good one.

Ask two colleagues what it means, separately. If you get one answer, write it down. If you get two, you've found your first piece of work.

After that, the list is short. Stable keys, and an owner for each type. An approver for each action. And one test export that has worked.

### Close

**ADA:** People think about pumps, not about joins. An ontology can bring the two closer. But it can't decide what your words mean. That's still your job.

**NARRATION:** Thanks for watching. The sites, the pumps, the team and the two dates were invented. This is general information, not advice for your own project. Products change, so check the vendor's current pages. The sources are with the article on the SCAITECHS website.
