# One Room List for Cleaning, Bookings and Space: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M"; SQL = "sequel"; RICS = "ricks". Read at about 150 words a minute.

Spoken words: 1459. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (101 words, about 0.7 min)

### Hook

**NARRATION:** In September, a wall goes up. One meeting room becomes two. In December, the cleaning sheet still shows one room, of thirty-one square metres.

Is anybody cleaning the second one? Nobody knows.

**MARK:** I'm Mark, an AI-generated presenter.

Nobody made a mistake here. The space planner changed the drawing. The receptionist added two rooms to the booking tool. Nobody told the cleaning supervisor. The building has three lists, and no list is the first to change.

I'll show you how to build one room list, how to link the others to it, and what to do on the day a wall moves.

## Part 2 (266 words, about 1.8 min)

### Few facts, clear owners

**MARK:** One room list doesn't replace the tools of each team. Cleaning keeps its sheet. Reception keeps its booking tool. The room list gives them all the same key.

And it should be boring. A room list becomes old when it asks for too much. So start with facts that at least two teams use.

A room code. The name on the door. What the room is for. The floor area, the floor finish, the number of seats. And two dates: valid from, and valid to.

The last two may look like office decoration. Wait until the wall goes up.

Each fact has one owner. The space planner keeps the code, the use and the area. Reception keeps the names and the seats. The cleaning supervisor keeps the floor finish.

Leave out anything that changes every week, like who sits where. That's a seat list. Leave out equipment as well. That belongs in the asset register, which points to the room code.

### Whose square metre?

**CHALLENGER:** Surely the area of a room is just a number?

**MARK:** You'd think so. But two correct people can give two areas. One measures between the walls. Another leaves out the columns, or the space under a low ceiling. A lease may use a third method.

RICS, a professional body for surveyors, publishes standards with defined terms. Choose one method for your list, and write its name in the header. Ask a surveyor which standard applies to your lease.

A cleaner needs the floor that must be cleaned, and that may differ from the lease. If you need both figures, use two fields, with two names.

## Part 3 (240 words, about 1.6 min)

### A code that survives

**MARK:** Now the code. People love to rename rooms. Oak becomes Innovation Hub, and two years later it's Oak again. The code should sleep through all of that.

A simple pattern is enough for most offices. The building, then the level, then a number that you never use again.

One warning. Don't put the use in the code. If the code says "meeting" and the room becomes a store, the code is wrong from that day. Keep the use in its own field, where it can change.

Keep the list of uses short, too. Ten to twenty types are normally enough. If two types are always cleaned, counted and booked the same way, join them.

And if your system already has a tree of sites, buildings and floors, use it. Rooms are the lowest level of that tree. They're not a second tree.

### Link, don't replace

**MARK:** The booking tool says "Oak". The cleaning sheet says "G Meeting". Do you have to win that argument? No. Nobody has to change a name on the first day.

You make a small link table. For each room in each list, it holds the name of the list, their code, your code, and their area if they keep one.

Sometimes there's no match. Then leave your code empty. An empty field is honest, and the next check will show it. A guess looks tidy, and hides the problem. So never guess a match only to complete the table.

## Part 4 (243 words, about 1.6 min)

### Two questions, two directions

**MARK:** Now let the lists talk to each other. The article has two short SQL checks. They were tested on SQLite, with invented data, and not on any CAFM product.

The first check asks: which lines in the team lists don't fit the room list? For our invented building, it returns three.

The booking tool has a room called Birch, with no match. The cleaning sheet still has a meeting room that closed on the first of September. That's our room with the new wall. And another meeting room has thirty square metres on the cleaning sheet, but twenty-four in the room list.

A small tolerance keeps the noise away. The example uses five per cent, so people look only at real differences.

**CHALLENGER:** Three lines. So we fix those, and we're done?

**MARK:** Not yet, because that check sees only rooms that a team has listed. It can't see a room that's missing.

So the second check turns the question round. Which open rooms does the cleaning sheet not know?

This is the part that people like to skip, and it's where the new rooms hide. It finds three more. Two are the new meeting rooms, so there's our missing change from September. The third is a store. And the store may be fine, because perhaps nobody should clean it.

Write that decision down, with a name and a date. Otherwise the same store comes back every month, like a cat that you fed once.

## Part 5 (224 words, about 1.5 min)

### The day the wall moves

**MARK:** Let's go back to that wall, and do it properly.

When one room becomes two, don't change the old line. Close it, and open two new ones. Then every old report still points to a room that existed at that time.

The old room had thirty-one square metres. The new ones have sixteen, and fourteen and a half. Together, that's thirty and a half. Where did the other half square metre go? It's the wall.

So the total of the building falls too, from three hundred and thirty-nine to three hundred and thirty-eight and a half. A small loss is normal after a split. A gain is a reason to measure again.

### One day, counted twice

**MARK:** Look closely at the dates. In our example, "valid to" is the first day on which the room no longer exists. Some systems store the last day instead.

Mix the two rules, and for one day a room is counted twice, or not at all. So write your rule in the header.

### Who hears about it

**MARK:** The step that people forget is the first one. The project tells the planner early, before the work starts.

Then the planner closes the old room, and opens the new ones. Cleaning, reception and the helpdesk update their links. The assets move to the new room codes. And the monthly check confirms that no list still uses the old code.

## Part 6 (227 words, about 1.5 min)

### The booking that nobody cancelled

**MARK:** Here's what happens without that first step. The case is invented.

Visitors arrive for a meeting. The room has become two smaller rooms, and the largest group of the day has no place to sit.

The drawing was right. The room was closed there. But months earlier, somebody had made a weekly booking, and the booking tool still accepted it.

No single tool was broken. The news simply stopped at the drawing.

The repair was simple. The planner now sends the closing date four weeks early, and reception moves the future bookings before the wall goes up.

### A small monthly habit

**MARK:** The first version of the list takes effort. Somebody must walk through the building with the drawing, and open doors. After that, a short monthly routine is enough.

Run both checks, and send each team only its own lines. Nobody reads a list that's mostly about other people.

Ask the project team which walls, doors or uses will change. Walk one floor, and compare ten rooms with the list. And close rooms with a date. Never delete them.

You don't need the whole estate on day one. Take one building and two teams. Cleaning and bookings are a good pair, because both feel the errors quickly.

When the list is right for them, use the same areas to check the cleaning hours, and the same codes on every helpdesk call.

## Part 7 (158 words, about 1.1 min)

### What to do tomorrow

**MARK:** So, tomorrow. Pick ten rooms on one floor. Write down what the cleaning sheet calls them, and what the booking tool calls them. Then go and stand in each one.

Is the room there? Is it still one room? You'll probably find a difference before you find a coffee. Good. Now you know which question to ask first: who should have heard about this change?

Give those ten rooms a code, and put both names next to it. That's the beginning of your link table.

### Close

**MARK:** Three teams can keep three tools. They just need one key, and somebody who tells them when a wall moves.

Both checks, the table of fields and the monthly checklist are in the article on the SCAITECHS website.

**NARRATION:** Thank you for listening. The building, the rooms and the figures were invented. Try the checks on a copy of your own data, and test them on your own release before you rely on them.
