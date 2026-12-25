# “15 kW”, “15000W”, “20HP”: Turn Mixed Units Into Numbers You Can Add Up: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL SERVER = "sequel server"; HP = "H P"; BTU = "B T U"; VRF = "V R F"; UK = "U K"; MRI = "M R I". Read at about 150 words a minute.

Spoken words: 1443. Estimated runtime at 150 wpm: 9:37 plus a 20 s end card.

## Part 1 (89 words, about 0.6 min)

### Hook

**NARRATION:** According to the register, one building has fifteen thousand and ninety kilowatts of heating. The boiler room has space for a small fraction of that.

Six boilers of fifteen kilowatts were correct. The seventh was also fifteen kilowatts. But somebody had tidied up the data, and removed one letter.

**MARK:** I'm Mark, an AI-generated presenter, and that building is invented.

We'll find that missing letter together. You'll see how to turn text into numbers that you can add up, and which values should make you stop and ask a person.

## Part 2 (234 words, about 1.6 min)

### A simple question

**MARK:** "How much power is installed in this plant room?" It sounds easy. Then you open the column.

One record says fifteen kilowatts. One says fifteen thousand watts. One says twenty HP. And one just says fifteen. It's all text, so a database sorts it like words, and it can't give you a total.

The quick fix is to delete the letters, and keep the digits. Now you have fifteen, fifteen thousand, twenty and fifteen. The total works. It's also wrong, and it looks very confident.

A safe repair keeps three things for each record. A number. A unit, in its own column. And the original text beside them. If something goes wrong later, that original is how you find your way back.

### Look at the shapes

**MARK:** Don't start with the values. Start with their shapes. Replace every digit with a nine, and count the results.

Two nines and "kilowatts" is one shape. Five nines and a W is another. A column with thousands of different texts often has only a few dozen shapes, and you can read all of them over one coffee.

Some shapes have one clear meaning. Others need a person. Is "fifteen to eighteen kilowatts" the lowest and the highest value, or a model with settings? Is "two times fifteen kilowatts" one asset, or two?

And what about seven, comma, five? In some countries, that's seven and a half. Or perhaps somebody forgot a digit.

## Part 3 (312 words, about 2.1 min)

### One unit for each quantity

**MARK:** Next, choose one unit for comparing. For motors, heating and cooling, the kilowatt is a natural choice in the UK.

Then write a small table. It lists every unit text that you accept, with its factor. One watt is a thousandth of a kilowatt. One megawatt is a thousand kilowatts. It isn't difficult. But it's written down, so everybody uses the same numbers, and a unit that isn't in the table can't slip through.

### The trouble with horses

**MARK:** Horsepower needs more care. Mechanical horsepower is about nought point seven four six kilowatts. There's also a metric horsepower, which is one point four per cent smaller. For a rough total, that's nothing. For ordering a spare motor, it matters.

Then there's boiler horsepower, which is a different and much larger unit. For boilers, take the output in kilowatts from the data sheet.

And cooling has its own trap. Suppliers of VRF air conditioning use HP as a size class. A ten HP outdoor unit gives about twenty-eight kilowatts of cooling, not seven and a half. HP can also mean "heat pump". Three meanings, two letters.

So use the horsepower factor only where it really means motor power. For the other classes, take the kilowatts from the data sheet.

One more label to know. If an air conditioner says BTU, it normally means BTU per hour. Check that with one or two data sheets, then write the decision in the unit table. Then nobody has to ask again next year.

**CHALLENGER:** Good, I'll be careful with horses. But K V A to kilowatts is easy, isn't it? There must be a number for that.

**MARK:** There isn't a fixed one. K V A measures apparent power, and that's a different quantity. You need the power factor of the equipment, or its load. Until a competent person gives you that, keep the value in K V A, in its own field.

## Part 4 (239 words, about 1.6 min)

### Convert only a complete match

**MARK:** Now the main rule, and it's strict. The whole text must be one number, followed by one unit. If anything is left over, the query doesn't guess. It sends the record to a person.

We tested that on thirteen invented values, in one database. Seven were converted. Four went to a person, because the text was a range, a multiplication, an unclear comma, or a number without a unit. And two had a unit that wasn't in the agreed table.

So six of the thirteen stopped, and each one had a reason. A query that converted all thirteen would have invented some of the answers.

### Where does the file come from?

**MARK:** There's a trap that this query can't see. A comma can mark thousands, as in the British way. In other countries, the comma marks the decimals, and the dot marks the thousands.

So a file from abroad may say fifteen thousand with a dot, and the query reads fifteen. Or it may mean seven and a half, written with three decimals, and the query reads seven thousand five hundred.

Both results say "converted". There's no warning at all, because for the query, nothing is wrong. So know where the file comes from, before you run it.

Capitals matter too. A small M and a large M are one letter, and a factor of one billion. That's milliwatts and megawatts. Some databases ignore capitals, and SQL SERVER often does. Test this case on your own.

## Part 5 (229 words, about 1.5 min)

### Ask common sense

**MARK:** A conversion can be correct, and the answer can still be absurd. A wall heater of five thousand kilowatts isn't a wall heater. Somewhere, the original was wrong.

The query did its work perfectly. It just can't know what a heater looks like.

So compare each value with others of the same class. Ask somebody who knows the equipment for a lowest and a highest normal value. Then list everything outside that range.

Two patterns come up often. The first is a value that's a thousand times too big, or too small. Somebody typed watts, and meant kilowatts.

The second is quieter. The electrical input was entered as the cooling output, or the other way round. Both are in kilowatts, so no unit check can find it.

### Back to the boiler room

**MARK:** Remember our seven boilers? Six times fifteen makes ninety. The seventh was fifteen thousand watts. Somebody removed the W, and the system read fifteen thousand kilowatts. Add ninety, and you get fifteen thousand and ninety.

The repair took minutes, because the original text was still in the export. Now the team checks the range before it publishes any total.

**CHALLENGER:** Then why keep the original text after the repair? It only confuses people.

**MARK:** Because without it, this story has no quick ending. The W was the only evidence. Store it in a separate column, and nobody has to add it up by mistake.

## Part 6 (179 words, about 1.2 min)

### Don't be too exact

**MARK:** Twenty horsepower, on a calculator, gives fourteen point nine one, and then six more digits. It looks very scientific.

But the label said twenty. The real value was probably rounded already. So store two decimals at most, and show one in reports.

Very small devices are the exception. Four watts would become nought point nought nought kilowatts. For those, keep more decimals, or compare them in watts.

Never convert back from the rounded value. If somebody needs horsepower, show the original text.

And when you order parts, or replace equipment, use the label or the data sheet. Never use the cleaned column. It's made for comparing and adding, not for buying.

### Close the door

**MARK:** Then change the form, so the problem doesn't come back. The field accepts only a number. The unit comes from a short list. The label says what you mean: heating output, cooling output or electrical input. And an unusual value for that class gives a warning.

Keep the original text available, and run the query again on each new file. Somebody, somewhere, is typing "twenty HP" right now.

## Part 7 (161 words, about 1.1 min)

### Try it on one column

**MARK:** Tomorrow, take one capacity column. Replace every digit with a nine, count the shapes, and print the list. Don't convert anything yet.

Mark the shapes with one clear meaning, and ask where the file came from, and how that country writes its numbers. Treat HP as horsepower only where it means motor power. Take the other shapes to somebody who knows the equipment. You'll learn more about your data in that one conversation than from a week of formulas.

### Close

**MARK:** The article on the SCAITECHS website has the unit table, the query and all thirteen test values. The same method works for flow, pressure, length and volume. Just use a separate table for each quantity, so nobody adds litres to kilowatts.

And if a number looks too big for the room, go and look at the room.

**NARRATION:** Thanks for watching. The buildings and values were invented. Test the query on your own database, and leave the technical decisions to a competent person.
