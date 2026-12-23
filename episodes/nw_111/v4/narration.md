# Maximo 7.6 to Maximo Application Suite 9.2: Where Did Everything Go?: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1506. Estimated runtime at 150 wpm: 10:02 plus a 20 s end card.

## Part 1 (136 words, about 0.9 min)

### Hook

**NARRATION:** A new colleague needs access to Maximo. It's a two-minute job. The administrator has done it for twelve years.

She opens the menu, goes to the place where she always goes, and stops. The screen is there. But this isn't where new people start any more.

Twenty minutes later, the new colleague has finished his coffee, and he's reading the fire instructions.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The people in this film are invented. The map isn't. It was checked in December 2026, and I'll tell you where it's still uncertain.

If you're moving from Maximo 7.6 to Maximo Application Suite 9.2, you'll have that moment too. So let's walk through the new building before you have to find something in a hurry.

## Part 2 (269 words, about 1.8 min)

### The good news first

**MARK:** The article follows 89 applications and tasks from the old system to the new one. And the largest group, 37 of them, didn't move at all.

Work Order Tracking is still Work Order Tracking. Assets, Locations, Job Plans, Inventory, Purchase Orders. Same names, same data model. The Maximo that you know is now called Maximo Manage, and most people will spend their day in there without noticing much more than a new header.

So where does the effort go? Into another group. Eighteen lines are marked as replaced. Most of those are about servers, sign-in and deployment. If you have one afternoon to study, spend it there.

And seven lines are simply gone. We'll come to those, because some of them may hurt.

### A new front door

**MARK:** The first surprise is the door.

In 7.6, you typed the address and you were in Maximo. Now you arrive in the suite. The suite is the building. It checks who you are, it knows your licences, and it shows you the applications you may use. Manage is one of the rooms.

Inside Manage, the old Go To menu now lives behind the icon with three lines, on the left. And at the top, there's a search bar. Type the name of an application, and it opens.

**CHALLENGER:** So I can search for a work order there?

**MARK:** For the application, yes. For the record, no. To find a record, you still use the Find field and the filters on the list, as before.

And if people get lost, the Help menu has guided tours. They used to be called "Take a tour". Now it's "Show me how".

## Part 3 (246 words, about 1.6 min)

### Three places for one administrator

**MARK:** Back to our administrator, who's still looking.

Her old job has been divided between three places. And there's a simple way to remember them. Manage decides how the application behaves. The suite decides who may come in. And the workspace, together with OpenShift, decides what runs.

So screens, scripts, workflows, escalations, reports and scheduled tasks? Those are still in Manage.

**CHALLENGER:** And users?

**MARK:** Upstairs, in suite administration. Together with sign-in, licences, certificates and the suite's email server.

And custom Java, languages, add-ons, server roles, logs and attachments? In the Manage workspace, or in OpenShift. That's the platform that everything runs on.

From version 9.1, a new person is created in suite administration, under Security, and then Users. That's the screen she needed.

### Two lists of groups

**MARK:** Now a warning. Security groups exist in two places. The suite has groups that work across its applications. But the permissions for applications, sites and data are still in the groups inside Manage.

If your groups come from a company directory, map them to the groups in Manage before the first synchronisation. And agree in writing which list is the master. With two masters, somebody gets access that nobody approved.

There's a change between versions, too. In 9.1, user records are copied between Manage and the suite. In 9.2, the agents that did the copying are removed, and the users are in the Manage database only. The user pages from IBM that the article lists still describe 9.1. So on 9.2, test this one yourself.

## Part 4 (276 words, about 1.8 min)

### The server that isn't there

**MARK:** Then there's the person who looks after the servers. For them, almost nothing is where it was.

WebSphere is gone. In its place, there are groups of small running units, called pods. Each group has a role. One serves the screens. One runs the scheduled tasks. One does integration. One prints the reports. IBM calls these groups server bundles.

It's worth asking which ones you have. If no bundle runs scheduled tasks, your escalations don't run either. They won't complain. They'll just be very quiet.

And the famous log file, the one that every administrator opens first? It's now the log of each pod, in the OpenShift console. You can also send the logs to cloud storage. The Logging application is still there, and it still sets the level of detail.

**CHALLENGER:** And where's the restart button?

**MARK:** Don't plan on one. There's a documented set of tools that can stop and start Manage, and the platform restarts pods by itself. But a button in suite administration could not be confirmed.

### Custom code in a parcel

**MARK:** You also don't build the big application file any more. You put your custom files into a zip archive, with the same folders as before. You place it at a web address, and you tell the workspace where it is. Then the system rebuilds itself.

Give each archive a version in its name. In one invented case, two environments used a file with the same name, and one of them had last been rebuilt from an older copy. The correction worked in test, and not in production.

And remember that Manage 9.2 runs on Java 25. So custom code has to be reviewed, rebuilt and tested again.

## Part 5 (232 words, about 1.5 min)

### The rooms that are closed

**MARK:** Now for what's gone.

The old Work Centers were removed step by step, in versions 8.9 and 8.10. Remote Java calls haven't been supported since version 8.0, so those integrations have to use the REST interface.

And then there's Maximo Anywhere. The map calls it replaced, because Maximo Mobile takes its place. But Anywhere itself works only up to 8.8.

**CHALLENGER:** We changed our Anywhere screens a lot. Will those changes move across?

**MARK:** No. IBM has no migration tool for those customisations. Maximo Mobile is installed as new. So make a list now. Every Work Center, every Anywhere application, and who uses it. Each one needs a replacement before go-live.

This is the part that hurts, because it's often the technicians who find out last.

### The rooms that opened

**MARK:** Some doors have opened, too.

Scheduler was a paid add-on. Now its graphical planning is included in Manage. But if you want the system to propose the best plan by itself, that's Maximo Optimizer, and it's a separate application in the suite.

Linear assets and Calibration were paid add-ons as well, and they're included now.

And the licences have a new currency, called AppPoints. Each person has a type, and the type decides what they can open, and how many points they use. In IBM's document for 9.1, a concurrent user can cost nothing, five, ten or fifteen points. Check your own contract before you do the sums.

## Part 6 (196 words, about 1.3 min)

### Day one, hands in pockets

**MARK:** So what should you do on your first day with access?

Look. Don't touch.

I mean it. Many settings in the workspace restart the system, or rebuild it. In another invented case, an administrator added a language in the test environment, just to see what would happen. What happened is that all the testers lost their sessions.

So sign in through the suite. Find the menu. Open Manage. Try the search bar. Write down the exact version and the components. Then look at administration, and at the workspace, the way you'd look at things in a museum.

And ask for permission to read the pods and their logs. You'll want that before the first problem, and not during it.

### What the map doesn't know

**MARK:** I promised to be honest about the map. Of those 89 lines, 65 are confirmed on a page from IBM. Seventeen are confirmed in part. And seven aren't confirmed.

Here's one that matters. The suite has its own email settings. But it isn't confirmed whether Manage still reads its own mail settings for workflow and escalation messages. So test those emails separately. An approval that nobody receives looks exactly like an approval that nobody wants to give.

## Part 7 (151 words, about 1.0 min)

### Ten names

**MARK:** Here's something small for this week.

Ask your team for the ten applications they use most. Look up each one in the article. Most of them will say "same", and you'll have ten calm colleagues.

For the ones that don't say "same", write down who owns the new place. The suite, the workspace, or Manage. If you can't put a name there, you've found your first question for the platform owner. The article has eighteen of them, ready to send.

### Close

**MARK:** The article is on the SCAITECHS website, with the complete map, line by line.

And our administrator? She found the screen, one floor up. Her new colleague has access now. He also knows exactly where to stand if there's a fire.

**NARRATION:** Thanks for watching. The people and the cases were invented. Names and screens can differ on your version, so confirm each step on your own system before you change anything.
