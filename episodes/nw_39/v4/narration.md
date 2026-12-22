# Custom REST APIs: From Home-Made Endpoints to the Maximo REST API and API Keys: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1577. Estimated runtime at 150 wpm: 10:31 plus a 20 s end card.

## Part 1 (85 words, about 0.6 min)

### Hook

**NARRATION:** IBM's own guide says it plainly. As delivered, any automation script in Maximo can be called through the REST API, by any user who's signed in.

That includes scripts nobody ever meant as an API. And scripts that change data.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn how to find the home-made endpoints in your Maximo, how to replace most of them without writing code, and how to close that open door.

## Part 2 (298 words, about 2.0 min)

### A promise somebody made

**MEI:** First, the words. A REST API is a way for one system to ask another for data over the web. An endpoint is one address that answers.

Maximo has a standard REST API. But over the years, a partner asks for something slightly different, and a helpful colleague writes a small piece of code with an address of its own.

Years later, three systems depend on it. The colleague has left. Nobody remembers making a promise, and three systems are still holding you to it.

Moving to Maximo Application Suite nine point two changes three things at once for that code. It runs on Java 25. Callers normally sign in with an API key, which is a long secret that replaces the user name and password. And the web address is new.

### Where they hide

**MEI:** Custom endpoints hide in five places.

Automation scripts, called by web address. Java handlers inside the old REST interface. Extra servlets, which are small Java programs that answer web calls. Object structures with their own processing class. And side applications that read the database directly.

To find them, make two lists. What exists, and what's really being called.

The first comes from Maximo. The article has a query for scripts with no launch point, and it changes nothing. A launch point is the event that normally starts a script, so a script without one is either a library or, quite possibly, an API.

The second list comes from the web server's access logs. Search a full year, so that the job that runs every January shows up too.

**CHALLENGER:** If it isn't in the log, can't I just delete it?

**MEI:** Not yet. The log may have started last month. Another server in front may be answering some of the calls. Ask the owner first, then retire it.

## Part 3 (309 words, about 2.1 min)

### Four places to go

**MEI:** Now you have a list, and there are four places each endpoint can go. Take the first one that does the job.

The first is a standard query. The caller names the fields and the filter, and Maximo answers. No code at all. Most endpoints of the "give me the assets on this site" kind end here.

The second is a saved query. The long filter lives inside Maximo, and callers send only its name.

A small trap here. That parameter is case-sensitive. IBM notes that if you misspell it, it's ignored without an error. So the caller receives everything, unfiltered, and it all looks perfectly healthy. Test that one on purpose.

The third is an action. It's a script that normally does one business step on one record, such as accepting a work order. You can tie it to a signature option, which is Maximo's word for a single permission.

The fourth is an API script, with its own address and its own answer. It's the most flexible, and it leaves you the most to look after.

**CHALLENGER:** And what if we just keep the old Java?

**MEI:** You can. Then it goes into the customisation archive, the package that carries your own code into Maximo. It's rebuilt for Java 25 and tested. Keep that for the cases a script can't handle.

### Fourteen endpoints

**MEI:** Here's an invented team. They find fourteen custom endpoints, and they plan to rewrite all fourteen as scripts.

Then they compare each one with the standard API.

Six simply fetch a few fields. Those become standard queries. Three only hold a long filter, so they become saved queries. Two become actions, and two become API scripts. The last one hasn't had a caller for a year, so it's retired.

Fourteen endpoints, and new code for only four. The cheapest code to test is the code you didn't write.

## Part 4 (136 words, about 0.9 min)

### What the caller has to change

**MEI:** Moving to the standard API does ask something of the caller. Tell them early, and tell them all of it.

The address changes. The password becomes a key, sent in a header, which is a labelled line that travels with the call.

The answer changes shape too. The records arrive inside a list called "member". They come in pages, with a link to the next page. If the caller reads only the first page, they'll be missing data and feel completely fine about it.

And the fields carry Maximo's own names, instead of the names somebody liked at the time.

If a caller really can't change, a small translation layer in between can help. Give it an owner and an end date. Temporary things without an end date have a way of retiring after you do.

## Part 5 (413 words, about 2.8 min)

### The script that remains

**MEI:** Our invented team keeps two API scripts. One feeds a dashboard that wants the number of open work orders for each status, on one site.

Before writing it, they check the standard API once more, and so should you. IBM's Maximo documentation lists group-by queries among the REST features, so a plain count may need no code at all.

This team wants a little more. They want IBM's internal status values, whatever each site calls them, plus a total and a version number, in one small answer. So they write the script.

For site one, it returns six counts that add up to a hundred and sixty-four. The dashboard gets one short answer, instead of thousands of rows.

Four rules keep a script like this safe.

Never paste the caller's text straight into a database filter. Bind it, which means it's passed as a value and can't act as a command.

Run with the caller's own identity. Never switch to an administrator inside the script.

Test the rights. A user from another site shouldn't see these numbers. Our example script doesn't check that by itself, so if it matters to you, add the check.

And publish the contract: the field names, the types, the errors and a version. You can add fields later. Don't rename or remove one inside the same version.

### Closing the door

**MEI:** Now, that open door. IBM's page on script handlers gives two ways to limit it.

The first covers every script together. In the Object Structures application, there's an action to add or modify an API route. Find the script routes, and give both of them, reading and sending, an application and a signature option.

The second covers one script. You add two variables to it. They name the application and the permission that a caller needs.

The page doesn't name a release, so confirm it on yours. And try it in a development system first, because a new limit can also stop callers that work today.

Then test it with a key that should be refused. A lock you've only tried with the right key isn't tested.

Standard calls need a check too. Object structures are protected only when one Maximo property is switched on, and each structure has its own authorisation. The article names the property.

One more thing about keys. A key carries all the rights of its user, and each user can have only one. So give every caller its own user, with only the rights it needs.

## Part 6 (169 words, about 1.1 min)

### Prove that old and new agree

**MEI:** Before you switch anybody over, record real answers from the old endpoint. A normal case, an empty one, a wrong input, and a large one.

Ask the new one the same questions, at the same moment, on the same data. Then compare field by field.

You'll find differences, and some are honest ones. A date in another time zone. A field that's missing, where the old answer had empty text. Explain each one to the caller before the switch, not after.

Then four tests. A call with no key: it should be refused. A key from another site: no data comes back. An empty site, or a stray quote mark: a clear error. And your busiest hour, at double speed: still inside the time you agreed.

**CHALLENGER:** And we leave the old one running, just in case?

**MEI:** That's the mistake to avoid. While the old address still answers, nobody has a reason to move. Switch each caller in their own window, close the old address, and prove that it's closed.

## Part 7 (167 words, about 1.1 min)

### Tomorrow morning

**MEI:** Tomorrow morning, start with the question from the beginning. Who can call a script in your system today? Ask it in a development system, with an ordinary user's key, and a harmless script that only reads.

Then run the query and search the logs. Put every endpoint you find under one of the four headings, or mark it for retirement.

Ask each caller how they sign in today.

And move one endpoint first. Choose one that only reads, because it's the easiest to compare, and a good first result makes the next conversation shorter.

### Close

**MEI:** The example script, a ready-made contract and the log searches are in the article on the SCAITECHS website. The script was run with stand-in classes, not on a real Maximo server, so treat it as a starting point and test it yourself.

Somebody made those promises years ago. You get to decide which ones to keep.

**NARRATION:** Thanks for watching. The team and its numbers were invented. Check IBM's documentation for your own release.
