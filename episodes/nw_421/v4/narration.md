# Plan an Office Move With One Seat List: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; HSE = "H S E"; IT = "I T". Read at about 150 words a minute.

Spoken words: 1486. Estimated runtime at 150 wpm: 9:54 plus a 20 s end card.

## Part 1 (100 words, about 0.7 min)

### Hook

**NARRATION:** After an office move, a new team member finds an empty desk, sits down, and unpacks. An hour later, the owner of the desk comes back from leave.

On the list, that desk was free.

**ADA:** I'm Ada, an AI-generated presenter.

A van that comes late is bad luck. Two names on one desk is not. That error can sit in the spreadsheet for three weeks, and nobody looks for it.

You'll learn how to plan a move from one seat list, how a short script finds the clashes, and how to find the right order when people must keep working.

## Part 2 (264 words, about 1.8 min)

### After the fifth version

**ADA:** A move list usually starts as a drawing with names on it. Then each manager sends corrections by email. After the fifth version, the drawing, the spreadsheet and the labels on the boxes say three different things.

So start with the seats, not with the names. Give each seat a code, and put that code on the desk before you plan anything. Let the code contain the room, so that the seat list fits the locations in your maintenance system.

Then make one line for each person. Which seat do they leave? Which seat do they get? How many boxes? And who has confirmed it, and when?

### The people who don't move

**CHALLENGER:** Why would I list somebody who isn't moving?

**ADA:** Because that's how our new colleague got the wrong desk. The list held only the people who moved. The owner stayed, so her desk had no line, and it looked free.

Include everybody in the area. If a person stays, their line has the same seat twice. Now a check can see the clash.

One owner changes the list. Agree a day when it's frozen. After that day, a change needs the owner of the list, a reason, and a new version number.

And please be careful with one thing. Many people will read this list: movers, IT, reception, managers. So never write health information in it.

If a seat must not change, write only, "Ask the workplace contact." Use the same words for every fixed seat, whatever the reason. Then the note itself gives nothing away. The details stay with the people who are allowed to see them.

## Part 3 (253 words, about 1.7 min)

### Three errors a script can find

**ADA:** Three errors cause much of the trouble. Two people get one seat. One person appears on two lines. Or a seat code doesn't exist.

A person who reads two hundred lines will miss some of these. A script won't. The one in the article is short, and it uses only the standard library of Python, so there's nothing extra to install.

Let's try it on a very small move. It's invented: nine people, and twelve seats.

The script gives one line back. Seat D two, two people planned. Persons seven and eight were both going there.

Nobody has moved a box yet, so this is the cheapest moment to find it. The planner looks at the list and gives person eight the free seat, D three. The check runs again, and this time it finds nothing.

Run the check on every new version.

### Where the check needs help

**ADA:** Know its limits too. If your team shares desks, two names on one desk may be correct, so you need another rule.

New starters and leavers have only one seat. Keep them in a separate list. The script doesn't see that list, so compare the two before each move. A new starter's seat must not be anybody else's new seat. And a leaver's seat is free only after their last working day.

And the script can't tell you whether a person agreed. That's why the list has a status column. It says who has confirmed the seat, and when. A list without clashes can still surprise somebody on the day.

## Part 4 (248 words, about 1.7 min)

### Who goes first?

**ADA:** Now the order. If you empty all the desks before anything is put down, the order matters little. If people must keep working, it matters a lot. Nobody can move to a desk that's still in use.

So a second small function groups the moves into rounds. In each round, every target seat is already empty. Run it only on a list that has passed the check.

In our example, three people can move at once, because their new seats are free. That's round one. One of them leaves a seat behind, and in round two, person two takes it. That frees another seat, and in round three, person one takes that.

### The circle

**ADA:** Then the script stops, with three people left.

Person four wants the seat of person five. Person five wants the seat of person six. And person six wants the seat of person four. Everybody is ready, and nobody can start.

One spare seat solves it. After round one, seat A five is empty. Person four goes there for a short time. Person six takes the seat that person four has left. Person five takes the seat of person six. Then person four leaves the spare seat, and moves to the right one.

That's four moves for three people. So plan the extra move, and tell person four why they have to pack twice. That conversation is much nicer before the day than on it.

Keep at least one spare seat until the end of the project.

## Part 5 (252 words, about 1.7 min)

### The work behind each line

**ADA:** The desk is only one part of a move. Every line of the list creates work for other teams.

IT moves the screens and checks the network point. Reception updates the door pass and the phone list. Cleaning takes care of the old desk before the next person arrives. Somebody records the new place of the furniture and equipment.

Make those jobs from the list, not from memory.

**CHALLENGER:** Then we create one job for each person and each task?

**ADA:** Do the sum first. Sixty people and five teams make three hundred jobs, and somebody must close every one. If your maintenance system can load jobs from a file, create one parent job for the move. Below it, one job for each team and round.

### Two points for a person, not a list

**ADA:** Two points need a person who looks.

The first is the workstation. In Great Britain, the Health and Safety Executive, or HSE, says that employers must assess the workstation of people who use screens every day, for an hour or more at a time. A new workstation, or a change to one, calls for an assessment again. So plan it as part of the move, and not for later.

The second is the escape route. New desks and stored boxes can block a route, or hide a sign. The person responsible for fire safety should look at the new layout before the move, and walk through it afterwards.

Keep the routes and exits clear during the move too. No boxes or furniture there, not even for an hour.

## Part 6 (213 words, about 1.4 min)

### When is it finished?

**ADA:** A move isn't finished when the van leaves. So decide what "finished" means, and count small, real things in the first week.

Give every call about the move one common code at the helpdesk. Then these calls don't disappear between the normal faults.

Here's an invented move of sixty people. On Monday there are fourteen open problems. On Tuesday, nine. Then five, then three. On Friday there's one left, and it has an owner and a date.

That's a healthy week. It didn't start at zero, but the number falls every day.

If it stops falling, look for one cause behind several calls. For example, one network cabinet can serve twelve desks. Twelve people report twelve problems, and the common code helps you see one.

If you had looked only at twelve separate calls, you'd have seen twelve small faults and no pattern.

Then compare ten seats with the list. Walk there and look. Is the right person at the right code?

### Don't throw the list away

**ADA:** Close the old seats, and give the list a named owner who stays after the project.

If the changes of each month go into it, the next move starts with facts. If they don't, the next move starts with a new drawing, and you already know how the fifth version ends.

## Part 7 (156 words, about 1.0 min)

### Your first step

**ADA:** Here's one thing to do tomorrow. Take the seat list for one area, and add the people who stay.

Then look for the three errors. Is there a seat with two people? A person with two lines? A code that doesn't exist? For a small area you can sort the columns and look. For a larger one, use the script.

If there's a move coming, ask one more question. Which seat will we keep empty until the end?

### Close

**ADA:** Boxes are heavy, and a spreadsheet is light. So move the problems while they're still in the spreadsheet.

The article on the SCAITECHS website has the full script, the function for the rounds, and a checklist from the first idea to the last box.

**NARRATION:** Thanks for your time. All people, seats and figures were invented. The script was tested with Python three on the data shown, so test it on your own release and your own list first.
