# Clean UK Site Addresses: Postcodes, Property Numbers and Places Without an Address: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; UK = "U K"; UPRN = "U P R N"; ZZ = "zed zed"; BT = "B T". Read at about 150 words a minute.

Spoken words: 1454. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)

### Hook

**NARRATION:** On a map of six hundred sites, forty of them sit exactly on top of each other. They're all at the head office.

One is a sports field. One is a pumping kiosk. And an engineer is standing in reception, looking for a car park barrier.

**ADA:** I'm Ada, an AI-generated presenter. That map is invented, but the reason behind it is easy to understand, and we'll come back to it.

First, you'll learn how to tidy UK postcodes, why a perfect-looking postcode can still be wrong, and how to describe a place that has no address at all.

## Part 2 (279 words, about 1.9 min)

### One field, three jobs

**ADA:** The finance team uses an address to send a letter. The help desk uses it to find the nearest engineer. The engineer uses it to find a door. One text field rarely does all three well.

That's why you find a postcode field with a postcode, a comma, and the words "rear gate". Somebody needed to tell the engineer about the gate, and there was space. The note is useful. It's only in the wrong place.

So a good site record answers four questions, each in its own field. Where does a letter go? Which building is it exactly? Where is it on the map? And which gate or door does a visitor use?

One safety point about that last field. Never write a gate code, an alarm code or a key safe code in it. Say who holds the code.

### Tidy first

**ADA:** Now the postcode. It has two parts. The first part has two to four characters. The second part always has three: one digit, then two letters.

That gives you a safe repair. Write everything in capitals. Remove all characters except letters and digits. Then put one space back, before the last three characters. It's always the right place, whatever people typed.

After that, test the pattern. The last two letters never use C, I, K, M, O or V. This rule comes from an archived UK government standard of 2002, so check the current official format before you reject a record because of it.

The pattern accepts the normal UK shapes. It doesn't accept one special code, or postcodes from other countries. So if you have sites abroad, store the country first, and test only the UK rows.

## Part 3 (243 words, about 1.6 min)

### The letter O

**ADA:** The article has a query for this. We tested it in one database, on twelve invented values. They all start with ZZ, which isn't a real postcode area.

A postcode in small letters, without a space, comes out clean. So does one with a hyphen. The one with "rear gate" stops, because it's too long. And another one stops because only the first part is there.

The interesting one has the letter O, where a zero should be. The two look so similar that it's easy to miss.

**CHALLENGER:** Why doesn't the query just change it to a zero?

**ADA:** Because it's probably a zero, and only probably. Let the query suggest the change. Then let a person confirm it, with the rest of the address.

### Looks real, isn't real

**ADA:** Now the surprise. One of our invented postcodes passes the test perfectly, and no such place exists. The pattern tells you that the text looks like a postcode. It can't tell you more.

So think of four levels. Level one is the format. Does it look right?

Level two is the list. Does this postcode exist, and is it still in use? The Office for National Statistics publishes a postcode directory for the UK. Read its user guide, to see how it marks postcodes that have ended.

An ended postcode is a clue that nobody has checked the record for years. And be careful, because a postcode can be used again, in a different place, after only two years.

## Part 4 (222 words, about 1.5 min)

### Right postcode, wrong place

**ADA:** The list tells you that a postcode exists. It doesn't tell you that it's yours.

Level three is the match. Does the postcode agree with the town and the street in the same record? This finds the error that hurts most: a real postcode that belongs to another place.

Put the town from the list beside the town in your record, and read the rows that differ. Expect some false alarms, because the postal town isn't always the town that people name.

And level four is the site itself. Do the people there confirm it? Record which level each address has reached.

### Read the licence

**ADA:** Before you load any address product, read its licence. The Royal Mail Postcode Address File lists the delivery addresses themselves, and it's a licensed product. Free lists have terms too. The Office for National Statistics asks you to show its source statements.

Northern Ireland needs extra care. Its postcodes start with BT. The licence page says that commercial use needs a separate licence, from Land and Property Services. So read the current terms before you load those rows.

Also remember personal data. Some addresses are homes. If your list shows who lives there, or who reported a fault, it holds personal data. Remove names and contact details from the copy that you use for cleaning. The check doesn't need them.

## Part 5 (290 words, about 1.9 min)

### A postcode is not a key

**CHALLENGER:** If two sites have the same postcode, they must be duplicates, surely?

**ADA:** No. One postcode usually covers several addresses. And a large site can have more than one postcode. So a postcode can't identify a building.

Great Britain has something better. It's called the Unique Property Reference Number, or UPRN. It has up to twelve digits, and it belongs to one addressable place. If the building gets a new name, the number stays. If a new building goes up on the same land, that one gets a new number.

The sources describe it for Great Britain. For sites in Northern Ireland, ask separately.

Does it find the gate? No. Neither does the postcode, and neither does your own site code. That's why the access note has a field of its own.

Three practical points. Store the number as text, because a spreadsheet can shorten a long number, and an export may lose the last digits.

Expect more than one. A building with flats can have a number for the whole, and one for each part. Write down which one you use.

And keep your own site code. The property number is an extra field, not a replacement. A new building may not have one yet, on the day when you need to log a job.

### Forty sites in one office

**ADA:** So, back to our map. Why were forty sites at the head office?

Because the postcode field was mandatory. A sports field may have no postal address. So people entered the postcode that they knew. The record looked complete, and the engineer went to the wrong place.

The team made the field optional, but only when a flag says "no postal address". Then the site teams sent one position for each of the forty places.

## Part 6 (186 words, about 1.2 min)

### Be honest about places

**ADA:** You can do the same. First, look for a property number, because even an electricity substation can have one. Then leave the postcode empty, set the flag, and fill in the position. That can be latitude and longitude, or a grid reference. Take it at the gate, not in the middle of the site.

Ordnance Survey has a free open product with a position for each property number in Great Britain. But a number with a position doesn't tell you the address. So you may need another source to match the two.

### The order of work

**ADA:** Work in a fixed order. Keep a copy of the original, and never change it. Move the access notes to their own field. Tidy and test the postcode. Compare it with an official list. Add the property number and the position.

Then comes the step that decides everything. Send each site team its own rows, and ask them to confirm. Only they know which gate is really open.

When the list is clean, turn the postcode test into a rule that runs on every load. Otherwise, the next file brings the next "rear gate".

## Part 7 (136 words, about 0.9 min)

### Ten postcodes tomorrow

**ADA:** Tomorrow, count the sites for each postcode in your list, and look at the top ten. If one postcode has far more sites than the others, don't clean anything yet. Ask why. You may find your own head office.

Then begin with the sites that get the most visits. A wrong postcode on a busy site costs you something every week. On a closed store, it costs very little.

### Close

**ADA:** The query, the results and the links to the official sources are in the article on the SCAITECHS website.

An address is only good if somebody can stand in front of it. So ask the people who already do.

**NARRATION:** Thanks for watching. The sites and postcodes were invented. Licences and formats can change, so read the current terms, and test the query on your own data first.
