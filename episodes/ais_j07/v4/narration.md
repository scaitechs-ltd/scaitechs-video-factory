# AI and Your Code: The Basics: narration

Presenter: Mei (AI-generated presenter, labelled on screen).

## Part 1 (462 words)

**MEI:** This little program runs without an error, and it calls an overdue job "not late". The code is two lines long, clean, and wrong. An AI tool could write it in seconds. Checking it still takes a person.

I'm Mei, an AI-generated presenter. Here are four checks to make before you use code that an AI wrote.

Let's look at the mistake first. The example is invented, but we really ran the code. You ask for a function that says if a job is late. The answer compares today with the due date. With real dates, that works.

But your list comes from a spreadsheet, and the dates are text. They're written the British way: day, month, year. So the computer compares characters, one by one, from the left. It looks at the day before the month and the year.

In our test, today is the twenty-third of December 2026. A job was due on the twenty-second of December. The code says late, and that's right, by luck. Another job was due on the thirtieth of November. The code wrongly says not late, because thirty is more than twenty-three. If you test only the first job, you trust the code.

So, check one: read. Can you explain each line in your own words? If not, stop here.

Check two: test. Use normal, empty and strange cases, with invented data. An empty date looks harmless until a script decides that it means "very old".

Check three: review. Ask a second person to look at the code. A colleague's simple question can save you: "What happens when the date is empty?"

Check four: release. Put the code in a test system first, and keep the old version. Your live system is not the place for a surprise.

There's one more trap, and it's a security risk. An AI tool sometimes recommends a package, a ready-made piece of code, that nobody ever made. A criminal can publish a harmful package under that invented name, and wait. Never install a package only because an AI named it. Find its official page, and ask your security or development team.

You can also make the request clearer. Say that the dates are text, with the day first. Say whether a job due today counts as late. Then give three dates with the right answer.

And if you're a beginner, start with reading, not writing. Ask an approved tool, "What does this code do?" Code can belong to your employer or client, so ask before you paste it.

An AI can write the draft, but a person stays responsible for the code. This is general information, not legal advice. Tools and rules change, so check the current official pages. The sources are in the article on the SCAITECHS website.
