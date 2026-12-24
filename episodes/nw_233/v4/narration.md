# Plant Networks and Maintenance Systems: Connect Them Without Opening the Door: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); OT = "O T"; DMZ = "D M Z"; CSV = "C S V". Read at about 150 words a minute.

Spoken words: 1314. Estimated runtime at 150 wpm: 8:46 plus a 20 s end card.

## Part 1: Hook (113 words, about 0.8 min)

### Hook

**NARRATION:** A plant has fourteen connections to the outside. Eight have no owner. And it all began with one friendly request for running hours.

**MEI:** I'm Mei, an AI-generated presenter. This is general information, not advice, and the sources are in the article.

Today: how to bring readings from the plant into Maximo, without letting the office network into the plant. You'll get a simple design, four rules, and an invented plant that goes from fourteen connections to three.

And one thing before we start. Changes to a control network can stop equipment, or hurt people. The owner of the plant and a competent control engineer decide what is changed, when, and how it's tested.

## Part 2: One useful number (124 words, about 0.8 min)

### How fourteen happens

**MEI:** A maintenance planner asks for something reasonable. The running hours of forty pumps, every day, in Maximo. Somebody opens a connection from the office network to the pump controllers. It works by Friday. Everyone's happy.

Next month a supplier needs remote support, and gets a connection too. Then comes a report. Then a shared folder. After five years there are fourteen openings, and nobody can say what they're for.

### Two different fears

**MEI:** Operational technology, or OT, means the systems that control physical equipment. Pumps, lines, lifts, ventilation.

If an email server stops, people are annoyed. If a controller stops, or receives a wrong value, a machine moves, or a person is in danger. And many controllers are old. They were never made to face an office network.

## Part 3: Ask for less (139 words, about 0.9 min)

### Which decision?

**MEI:** So begin with a question that costs nothing. What do you need the number for?

For most planned maintenance, one reading of running hours a day is enough. A temperature every fifteen minutes can support a condition check. Values every second belong in the plant's historian, the database that stores measurements over time.

Look at the difference, in an invented plant. A tag is one measured value. Two thousand tags, every second, make almost a hundred and seventy-three million values a day. A hundred and fifty useful tags, every fifteen minutes, make fourteen thousand, four hundred. For this team, that's enough.

Write one line for each value: the asset, the unit, how often, and the decision it supports. If nobody can name the decision, leave the value in the plant. The safest connection is the one you don't need.

## Part 4: Three zones (373 words, about 2.5 min)

### The middle

**MEI:** Now the design. Think of a kitchen and a dining room, with a hatch in the wall between them. The kitchen puts plates in the hatch. The waiter takes them from the hatch. No guest ever walks into the kitchen.

The plant is the kitchen. The business network, with Maximo, is the dining room. The hatch is a middle zone, which engineers often call a demilitarised zone, or DMZ. Both sides may talk to the middle. They never talk to each other.

### Four rules

**MEI:** Four rules make it work.

One. The plant starts the conversation. A system in the plant opens the connection, and sends its values to the middle. So for these values, the plant's firewall needs no opening for connections from outside.

Two. Maximo collects from the middle. If somebody breaks into the business network, they find a list of values, not a controller.

Three. Different accounts on each side. An office password must not open anything in the plant. A shared directory of users is a bridge that no drawing shows.

Four. Nothing in Maximo changes the plant. A work order may ask a person to change a setting. It doesn't write the setting.

**CHALLENGER:** We have a firewall. Isn't that enough?

**MEI:** A firewall does what its rules allow. If one rule lets the office reach a controller, the firewall holds that door open, politely, all day. The design decides which doors exist.

For a very sensitive plant, there's a device called a data diode. It physically lets data pass in one direction only. It costs money, and some protocols need special software, so let the risk decide.

If you use Maximo Monitor, place its gateway where the plant owner agrees, and let it send outwards. The ports and addresses it needs depend on your version. That's to confirm with IBM, before anyone writes the firewall rule.

### What to read first

**MEI:** And if you read one text, start with the principles for secure connectivity in operational technology. They come from the National Cyber Security Centre in the United Kingdom, with partner agencies, and they date from January 2026. It's guidance. No text can say that a certain drawing makes you safe, or compliant. Some sectors have their own legal duties, so your advisers decide which ones apply.

## Part 5: The supplier's visit (90 words, about 0.6 min)

### From a line to a visit

**MEI:** Remote support is a connection too. A permanent private line for each supplier is comfortable. It's also a door that nobody watches.

Replace the lines with one gate for everybody. It's closed. It opens for one job, for one named person with a second factor, which means a second proof of identity. A plant engineer approves the session, and can stop it.

Here Maximo can help the plant. The work order gives the visit a number, a reason, an asset and an end time. No open work order, no visit.

## Part 6: From fourteen to three (237 words, about 1.6 min)

### The invented plant

**MEI:** Let's count. This plant is invented. Its owner lists every connection between the plant and anything else.

Nine go from the office straight to controllers, to read values. And here's the uncomfortable detail. Two of those nine could also write. Three are permanent lines for suppliers. Two are shared folders for exporting files.

Fourteen. Twelve of them start outside, and enter the plant. Eight have no owner. Ten have passed their review date.

### What stays

**MEI:** The new design keeps three.

First, the plant publishes a hundred and fifty values to the middle, every fifteen minutes. Second, the business side collects them from the middle, for Maximo. Neither can change the plant. Third, one supervised gate for remote support. That one can change the plant, but only while an engineer has opened it.

Permanent openings into the plant: from twelve, to zero. The planner still gets the running hours. And the owner can explain every line, on one page.

### The report that was empty

**CHALLENGER:** So on Monday we just close all the old ones?

**MEI:** Slowly. Another invented team closed an old shared folder one afternoon at two. On the first day of the next month, the energy report was empty. The folder had a user whom nobody had asked, because the list came from the firewall, not from people.

So first, switch each connection off for one agreed day, with a plan to go back. Remove it only after a full month without a complaint.

## Part 7: Cut the line (124 words, about 0.8 min)

### Once a year

**MEI:** One more test, and it's the honest one. If the office network is under attack, can the plant cut the connection at once, and keep running?

Agree who may do it, day and night. Then try it, once a year, in a planned test. Take the readings by hand for the day. Then connect again, and load what's missing.

For that, the middle zone must store values for some days. And every reading must carry the time of the measurement, not the time of the load. Otherwise your pumps seem to run a whole week in one hour. Impressive pumps.

Watch the silence too. If no value arrives for an hour, somebody should know. A broken link looks exactly like a healthy, quiet plant.

## Part 8: Tomorrow morning (114 words, about 0.8 min)

### A list, not a firewall

**MEI:** Tomorrow morning, don't touch the firewall. Invite three people to one table: the plant owner, the control engineer and the maintenance planner.

List every connection, with its purpose and its direction. Give each line an owner and a review date. Then discuss first the ones that enter the plant and can write.

There's a small free program with the article that reads such a list from a CSV file, and prints the questions to ask. It never touches the network. You'll find it, with a sample of fourteen connections, on the Sky Tecks website.

**NARRATION:** Thanks for watching. Let the plant pass the plates through the hatch, and keep the guests out of the kitchen.
