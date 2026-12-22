# Moving Mainframe Data: Files, Code Pages and Packed Decimals: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; EBCDIC = "eb see dick"; COBOL = "coh bol"; FTP = "F T P"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1342. Estimated runtime at 150 wpm: 8:57 plus a 20 s end card.

## Part 1 (88 words, about 0.6 min)

### Hook

**NARRATION:** Send a mainframe file the friendly way, as text, and you can destroy the amounts in it.

The letters arrive beautifully. The file has every record. No error appears. And the numbers may be gone for good.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

By the end, you'll know how to move the file without damage, how to read a packed number by hand, and how to prove that what you have is what the mainframe had.

## Part 2 (199 words, about 1.3 min)

### Four things to ask for

**MARK:** You receive a file from a mainframe. No line breaks. No column names. Half of it looks like text, and half looks like noise.

The file is probably fine. You just can't read it yet. So ask the mainframe team for four things.

The copybook. That's the description of the record, written in COBOL, the programming language that many of these files come from.

The code page. That's the table that says which byte is which letter.

The record format. Is every record the same length, or not?

And the control totals. How many records, and the sum of one amount. Ask for those now, while the person who can produce them still answers your emails.

### Do you need it at all?

**MARK:** Before you decode anything, ask whether the mainframe can do the work for you.

If the data is in DB2 on the mainframe, its unload utility can write ordinary text, in Unicode. Then there's nothing to decode.

If it's in a flat file, a sort utility can often turn the packed numbers into readable digits, in one job step.

And if nobody has time over there, or the file is an old copy, you decode it yourself. That's the rest of this video.

## Part 3 (284 words, about 1.9 min)

### Binary, or lose the numbers

**MARK:** Here's why the transfer matters so much.

Mainframes write text in a family of tables called EBCDIC. Your server uses a different one. So a text transfer helpfully translates every byte.

For letters, that's right. But packed and binary numbers aren't letters. Their bytes only look like letters to a program that's trying to be kind.

It translates them anyway, and what's left isn't a number any more.

So the rule is short. If one field in the record is packed or binary, send the whole file in binary mode. Convert it afterwards, field by field.

**CHALLENGER:** Can't we just translate it back?

**MARK:** Don't count on it. The damage may not be reversible. If the original is still on the mainframe, send it again, today. The bad case is finding out next year, when it isn't.

### Read one packed number

**MARK:** Now let's read one by hand. You only need to do this once in your life, and you'll never fear it again.

A packed number puts two digits in each byte. One digit in each half. The very last half byte is the sign.

Say the file holds five bytes. Written out, they read: zero one, two three, four five, six seven, eight C.

Read the digits: zero, one, two, three, four, five, six, seven, eight. Then the letter C, which means plus. D would mean minus. And F means the field has no sign, so it counts as plus.

And the decimal point? It isn't there. It's never stored. The copybook has a letter V that says where it belongs.

With two decimals, our number is one hundred and twenty-three thousand, four hundred and fifty-six, point seven eight. Five bytes. Rather elegant, for something so rude to newcomers.

## Part 4 (210 words, about 1.4 min)

### One hundred times too rich

**MARK:** Now watch what that missing decimal point can do. This example is invented.

Ten thousand invoices arrive from the mainframe. Somebody counts them. Ten thousand. Everybody's happy.

Then somebody adds up the amounts. One hundred and twenty-five million.

The mainframe says one million, two hundred and fifty thousand.

Every record is there. And every amount is wrong, by exactly one hundred times.

That exact factor is the clue. The layout had missed the V, and the two digits after it. Two decimal places, one hundred times.

The team corrects one field, runs the file again, and the totals agree.

It took a minute to find, because they had a control total. With only a row count, the company would have loaded the richest month in its history.

### Four checks, in order

**MARK:** So here are the four checks, in order.

First, the file size. If every record has thirty-nine bytes, the size must be a multiple of thirty-nine. If it isn't, stop there. The layout or the transfer is wrong.

Second, the record count, against the mainframe.

Third, the sum of an amount, against the mainframe. That's the one that finds the hidden errors.

And fourth, a real user looks at a sample on the screen. They'll see in ten seconds what you'd never notice.

## Part 5 (240 words, about 1.6 min)

### The wrong pound

**MARK:** Next trap: the code page.

EBCDIC is a family, and the relatives look alike. In the common tables, letters and digits sit in the same place. So if you choose the wrong one, almost everything looks right.

The difference is in signs and accents. One byte is a dollar in the United States table, and a pound in the United Kingdom one.

A pound sign that becomes a dollar sign isn't a small display error. So test with a record that has a pound sign, a hash, a bracket or an accent in it. And ask somebody who knows the correct text.

Sort order changes too. EBCDIC puts small letters first, then capitals, then digits. Modern tables put the digits first. So a program that expects a sorted file can fail, even when every value is correct.

### Where does a record end?

**MARK:** Last trap. Where does each record end?

If all records have the same length, you count. If they don't, each record starts with four extra bytes, and the first two give the length, including those four bytes.

So if the length says forty-three, you take away four, read thirty-nine bytes, and jump to the next one.

But by default, the mainframe's file transfer, FTP, removes those four bytes. And then nobody can find where the records end.

There's an option that keeps them. The command is in the article. Use it with a binary transfer, and test it with a small file first.

## Part 6 (162 words, about 1.1 min)

### The mistakes

**MARK:** One more mistake, because it's made with the best intentions.

Old files are full of fields that nobody ever filled in. An amount made of spaces. A date made of zeros, or of nines.

It's tempting to turn them all into zero, or into nothing, and move on. Don't do it silently.

**CHALLENGER:** But it's only an empty field. Who cares?

**MARK:** The person who has to know whether the amount was zero, or was never entered. Those are two different facts.

And a date of nines may mean "no end date", while a date of zeros means "not known". The business owner decides what each one becomes. You keep a record of the difference, so the count still agrees.

So a good decoder refuses a bad value. It writes down the position, the reason and the bytes, and it carries on. The script with the article does that. Its sample file has one broken record, on purpose, so you can watch it complain.

## Part 7 (159 words, about 1.1 min)

### Tomorrow morning

**MARK:** Tomorrow morning, send one email to the mainframe team. Ask for the copybook that wrote this file, the code page, the record format, and two control totals.

Then run the script on its own sample. It only needs Python. Four records go in, three come out, and one is rejected with a reason.

After that, try your own file. A small one, in binary.

And when it works, keep the original file, the copybook and a checksum together. A checksum is a code that shows if one byte has changed. If a question comes up in two years, you can decode it again.

### Close

**MARK:** If you keep one thing, keep this. Counting the records tells you that everything arrived. Only adding up the money tells you that it arrived correctly.

The article on the SCAITECHS website has the decoder, the byte map and every source.

**NARRATION:** Thanks for watching. Test with a small file first, and never throw away the original.
