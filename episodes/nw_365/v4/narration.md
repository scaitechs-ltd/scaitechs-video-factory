# One Number for the Whole Life of an Asset: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; NTH = "N T H"; BLR = "B L R"; MRI = "M R I"; SQL SERVER = "sequel server". Read at about 150 words a minute.

Spoken words: 1443. Estimated runtime at 150 wpm: 9:37 plus a 20 s end card.

## Part 1 (100 words, about 0.7 min)

### Hook

**NARRATION:** A boiler has the number NTH, BLR, zero two, twenty sixteen. North building, boiler, the second one, installed in 2016. Beautiful. Everybody can read it.

Then the boiler moves to the south building. The site is renamed. And a surveyor finds that it was installed in 2014.

**MARK:** I'm Mark, an AI-generated presenter.

The building and the year in that clever number are now small lies.

I'll show you how to build a number that never becomes wrong. You'll see how one extra digit catches typing errors, and what to do when an asset is moved, replaced, split or found twice.

## Part 2 (258 words, about 1.7 min)

### Which one, and nothing else

**MARK:** That invented team now has two bad choices. It can keep a number that's wrong. Or it can change a number that's printed on labels, certificates and old jobs.

So let the number answer only one question: which one? Fields that you can correct answer everything else. The building goes in the location. The type goes in the class. The year goes in the install date. And the owner goes in the contract.

What stays is a plain number, like one hundred thousand and sixteen. It says nothing. That's its great talent.

### Rules for a boring number

**MARK:** A few rules keep it boring.

There's no meaning inside. All numbers have the same length, so a missing digit is easy to see. Use digits only, because a letter O and a zero look like twins.

Never start with a zero, because spreadsheets often remove it. They're only trying to help.

Never use a number twice. Then old jobs always point to the right asset. And let one digit check the others. I'll come to that in a moment.

How long should it be? Six digits fit a few thousand assets well: five for the count, and one for the check. If you start at ten thousand and one, that gives you eighty-nine thousand, nine hundred and ninety-nine numbers. Choose a longer number if you may join with other registers.

**CHALLENGER:** Our system already creates its own number. Should we add this one as well?

**MARK:** No. Use the one you have, and don't invent a second. The rules about moves, repairs and replacements still help you.

## Part 3 (253 words, about 1.7 min)

### The digit that says no

**MARK:** Now the check digit. It's the last digit, and it's calculated from the others.

If somebody types one digit wrongly, the calculation no longer fits. So the form can refuse the number. Without it, the wrong number may belong to another real asset. And off goes the engineer, to repair something that works.

A well-known way to calculate it is the Luhn method, which is also used for payment card numbers. The article has the Python code, and it's short.

How much does it catch? We tested every possible five-digit combination, all hundred thousand of them, each with its check digit. We tried every single wrong digit. That's five million four hundred thousand errors, and it caught them all.

Then we swapped two neighbouring digits. That's four hundred and fifty thousand errors, and it caught ninety-seven point eight per cent. The ones it missed are always a zero and a nine that changed places.

### What it can't see

**MARK:** Two limits. The code accepts a number made only of zeros. So let the form also refuse every number that starts with zero.

And a check digit finds typing errors, not wrong choices. If an engineer reads the label of the machine next door, the number is valid, and still wrong. So show the asset name and place on the screen, and ask for a quick look before saving.

If your system can't check a number while somebody types, run the check on an export every night. Then send back the failures. It's slower, but it still finds them.

## Part 4 (216 words, about 1.4 min)

### Two teams, one register

**MARK:** Here comes the survey. Two teams walk through the buildings and add assets. They must never give out the same number.

So give each team a block, and write it in a small table: the team, the first number, the last number and the date. When the survey ends, the unused numbers come back, and you mark them as unused. Nobody else gets them during the same survey.

A short query then finds the numbers that came from the wrong block, or from no block at all. In our invented test, it found two of five assets. One came from the other team's block. The other was outside every block.

The queries ran in two small databases, not on Maximo or MRI Evolution. For SQL SERVER, there's one small change, and the article names it.

### The label on the lid

**MARK:** And please think about where the label goes. In one invented plant room, two identical fans were cleaned on the same day. Each label was on a removable cover. The covers were swapped.

For a year, each fan collected the history of the other.

The number was perfect. It identified the cover. The serial numbers showed the error in the end. So the team moved the labels to the fixed frame, and added a serial number check to the yearly visit.

## Part 5 (318 words, about 2.1 min)

### Ordinary days

**MARK:** Most numbering problems start on an ordinary day. Something changes, and nobody knows the rule.

So agree the answers once. The asset moves to another room. The number stays, and you record the new location. A part is changed. The number stays. The label is lost. Print the same number again.

And if something comes back after storage, it gets its old number back. It never lost it, really. You record the new location and the date.

The whole machine is replaced. Now the new machine gets a new number. The old one is retired, and you make a link between the two.

An asset is found twice in the register. One number survives. The other is retired, and points to the survivor.

A group is split into single assets. Each one gets a new number, and the group record is retired.

And when something is sold or scrapped, the number is retired for good. You record the date and the reason.

**CHALLENGER:** We changed the motor, the fan and half of the case. Is that still the same machine?

**MARK:** That's a question for philosophers, and for whoever has to print the label. A simple rule is the data plate. If the maker's plate with the serial number leaves the site, the asset has left too.

### Other people's numbers

**MARK:** You're not the only one with numbers. The building owner has one. So do the lift contractor and the finance team.

Don't replace yours with theirs, and don't hide theirs in the description. Keep them in a separate table, with an owner and an end date. When a contract ends, you close those rows and add the new ones. Your labels, jobs and documents stay as they are.

Then check whether one outside number points to two assets at the same time. That isn't always an error. A finance number may cover a whole group. So agree which owners may have such cases.

## Part 6 (128 words, about 0.9 min)

### Eight thousand clever codes

**CHALLENGER:** We already have eight thousand numbers with a meaning inside. Do we change them all this weekend?

**MARK:** Please keep your weekend. Every change breaks a link in a label, a certificate or somebody's spreadsheet.

Change the rule, not the history. Choose a date. From that date, nobody creates codes with a meaning, and new assets get a plain number with a check digit. An old asset keeps its old code until the machine itself is replaced.

Then comes the hardest step. Stop reading the old codes. Treat them as plain text.

Reports often cut the building or the type out of the number. Find those reports first, and make them use the location and class fields. Otherwise, your first plain number will appear in no building at all.

## Part 7 (170 words, about 1.1 min)

### One search for tomorrow

**MARK:** Tomorrow, ask one question in your team. Which reports and interfaces read a meaning inside the asset number?

Then write the rules on one page, and agree the event table with the engineers and with finance. Give each survey team its block before the first visit. And before you print a single label, test the check digit on your own numbers.

Write the reports down, too. That list tells you what will break on the day of the first plain number, and it's much nicer to know before.

Then name one person who may retire a number. One, not a committee.

### Close

**MARK:** A good asset number is like a good referee. If you never have to talk about it, it's doing its job.

The code, the queries and the table of events are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The organisations, numbers and results were invented, apart from the check digit test, which you can repeat. Test everything on your own release before you print a label.
