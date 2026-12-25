# One Load for Test and Live: Parameters That Keep Them Apart: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SSIS = "S S I S"; SQL SERVER = "sequel server"; AES = "A E S"; XML = "X M L"; JSON = "Jason". Read at about 150 words a minute.

Spoken words: 1489. Estimated runtime at 150 wpm: 9:56 plus a 20 s end card.

## Part 1 (117 words, about 0.8 min)

### Hook

**NARRATION:** On Tuesday, a new version of a load goes live. It runs. It ends without errors. And no new jobs arrive in the reports.

In live, one folder path still pointed to the test folder. The load was happily reading an old file.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and you'll find the sources in the article.

That story is invented, but the habit behind it isn't rare. Somebody copies a job from test to live, and then edits it by hand. Today you'll learn how to move one job everywhere, where its values should live, and how one tiny table can stop a test load from writing into the live database.

## Part 2 (223 words, about 1.5 min)

### Move the job, never the values

**MARK:** A load normally passes through two or three environments. Development, test, live. The steps stay the same. Only a few values differ, such as server names, folders and accounts.

If those values sit inside the job, somebody has to open it and change it for each environment. So the version that runs in live is never the version you tested. You tested its cousin. They look alike, and one day they'll behave differently.

If the values sit outside, you move the same file everywhere. That's the whole idea.

### Four homes for a value

**MARK:** Open one job, and write down every fixed value. Then give each one a home. There are four.

Environment values, like servers and folders, are stored once for each environment.

Run values, like the business date, are given at each start.

Secrets, like passwords and keys, go into a vault, or another protected store.

And the fourth group is the one people miss. Business rules. A list of status codes isn't a parameter. It's data. Put it in a table, with an owner who can change it without calling a developer.

**CHALLENGER:** Then why not turn everything into a parameter, and be ready for anything?

**MARK:** Because a job with forty parameters has forty ways to be wrong. If a value never changes between environments or between runs, leave it in the job. It's quite happy there.

## Part 3 (282 words, about 1.9 min)

### What Pentaho gives you

**MARK:** So where does each tool keep these values? Let's take three.

Pentaho normally reads its variables from a properties file in its home folder. Each server has its own file, and the job only uses the names. Run values come in on the command line. But a setting can move that home folder, so confirm the place on your version. A job that reads the wrong file gets the wrong values.

And a word about passwords. An encrypted password in a Pentaho file needs a second look. Don't assume that the default method is strong. Treat it as hidden text, not as a safe store, until you've confirmed it for your version. Pentaho also documents an AES option, so ask which one your server uses. Protect the file with access rights, and give the account as few rights as possible.

### The design value that comes back

**MARK:** Next, SSIS, the integration tool that belongs to SQL SERVER. Its catalog can hold one environment for each set of values, and you connect those to the parameters of the project.

Here's the part to remember. If a parameter points to an environment variable that can't be found at run time, SSIS uses the design value. That's whatever the developer typed, perhaps on a Friday, perhaps with a test server in it.

The cure is a setting called "required". A required parameter needs a value from the server, or from the start command. After deployment, its design value is never used.

So mark every server and database name as required. Leave no real name in the design value, so there's nothing to fall back on. And run the Validate command after each deployment, because it shows references to variables that don't exist.

## Part 4 (306 words, about 2.0 min)

### Same secret names, different vaults

**MARK:** Third, Azure Data Factory. Here you have a separate factory for each environment, and the release can replace the global parameters.

For passwords, Microsoft advises one key vault for each environment, with the same secret names in all of them. Then only the name of the vault changes. Never make a password a parameter. Make the name of the secret the parameter.

Use an underscore in the name of a global parameter, not a hyphen. And stop a trigger before you change its definition, then start it again after the release.

And before you put an exported connection into version control, remove the encrypted credential from the file. It only works in the factory that created it.

### Let the database say where it is

**MARK:** Parameters can be wrong. A copied file, a forgotten edit, a restored database. Any of those is enough.

So let the target introduce itself. Create one small table in every database that your loads write to. If the database belongs to a supplier's product, agree that with the supplier first. It holds one row, with one word. "Test", for example, or "Live".

The first step of every job reads that word, through the same connection that the load writes with. It compares the word with the environment the job was told to use. If they match, the job may run. If they don't, it stops. Keep that expected name apart from the connection values. If both sit in one copied file, both say "Live", and the guard sees nothing wrong.

We tested the check in SQLite. The table says "Test", and the job expects "Test". It runs. The job expects "Live". It stops. If the table is empty, it stops. If the table holds two names, it stops. And if the table doesn't exist, the query fails, so the job stops as well.

It fails on the safe side.

## Part 5 (218 words, about 1.5 min)

### Where the guard has gaps

**CHALLENGER:** So with that little table in place, test can never touch live?

**MARK:** No, and I'd like to be clear about that. The guard protects you against mistakes. It doesn't replace access rights. The test account should have no right to write to the live database at all.

And there's one dangerous moment. You copy live into test, to refresh the data. The copy brings the live name with it.

So now the test database says, "I'm live." The guard will refuse your test jobs, which is only annoying. But a job with live values could still reach the copy.

After every restore, change that name before you start any job. Make it a line in the refresh instructions, not something that one person remembers.

### Look at both ends

**MARK:** Let's go back to our Tuesday. Would the guard have caught it?

It wouldn't. The guard checks the target, and the target was right. The source was wrong. One folder path had been typed inside the job, so in live it still read from the test folder.

The fix had two parts. The path became a required parameter. And the first step now stops when the file is older than one day.

So check both ends. Where am I writing, and what am I reading? One question without the other is half a lock.

## Part 6 (179 words, about 1.2 min)

### Which values did that run have?

**MARK:** One day, somebody will point at a strange figure. The first question is always the same. Which values did that run use?

So store them with each run. The environment name, the business date, and the version of the job. Never a password.

SSIS has a view that shows the values of each execution, and it hides the sensitive ones. Data Factory shows parameters in its list of pipeline runs. In Pentaho, write them to the log in the first step. Then the strange figure has a history, and you don't have to rebuild that night from memory.

### Prove that nothing is left inside

**MARK:** And before every release, do one search. Pentaho jobs and SSIS packages are XML files. Data Factory definitions are JSON files. So they're all text, and text can be searched.

Look for the names of your servers, folders and accounts. The search must find nothing outside the files that hold the values.

If it finds something, good. You found it at your desk, on a normal afternoon, with a cup of tea. The other way to find it is in live.

## Part 7 (164 words, about 1.1 min)

### Tomorrow morning

**MARK:** Tomorrow morning, pick one load, and run that search on its files. Type the name of your test server, and press Enter.

If you get a result, you've found your first parameter. Move it out of the job, and test the same file again. The file that passes is the file that goes to live, without another edit.

Then add the small table to your test database, and do something slightly rude. Keep the test connection, change only the expected name to "Live", and see whether the job refuses. A guard you've never seen say no is only a hope.

### Close

**MARK:** One tested job, and two sets of values. That's what you want to have in the end.

The guard, the search command and a release checklist are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The case and the names were invented, and the guard was tested in SQLite. Check each setting for your version, and test it on your own release.
