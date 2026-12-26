# AI and Your Database: The Basics: narration

Presenter: Mei (AI-generated presenter, labelled on screen).

## Part 1 (438 words)

**MEI:** One job disappears from the count, and the database shows no error.

You asked an AI tool for a query, and the query ran perfectly. The answer is still wrong.

I'm Mei, an AI-generated presenter.

Four simple steps help you use AI with a database, and keep a mistake small.

First, ask where the AI stands. Outside, it sees only the text that you type, and you run the query yourself. Beside, it also sees the names of your tables and columns. Those names can be confidential. Connected, it runs queries on the database itself. Then it can read real records, and change them if its account allows it. A beginner learns best outside. A connection needs a decision by the person responsible for the database.

Second, test with five invented rows. Here's our invented table, with five repair jobs. Two are open, two are closed, and one has an empty status. How many jobs are not closed? Count with your finger: three. But a simple query for "status is different from closed" says two.

The empty status is the problem. A database calls it NULL, which means "unknown". It can't say that an unknown value is different from closed. So it leaves the row out, without a word. Tell the query to include the empty status, and you get three. The AI couldn't know that your table has empty fields. You can tell it. Better still, you can test it.

Third, use a lock, not a request. "Never change the data" in a prompt is only a request. A permission is a lock, because the database itself refuses. So ask your database administrator for a separate account that can only read.

Read-only doesn't mean harmless, though. The account can still show names, addresses and prices to the AI tool. Give it only the tables that it needs.

Fourth, keep a test copy and a tested backup. Fill the test copy with invented data, so the AI never touches live records. And a tested backup is one that somebody has already restored once. No single layer is enough.

One firm rule: never run a query from an AI on a live database by yourself. Be most careful with INSERT, UPDATE, DELETE or DROP, because they change things. Ask the database administrator first.

Today, copy five invented jobs into an AI tool that you may use. Ask for a query that counts the jobs not closed. Then look for the empty status.

This is general information, not legal advice.

Rules and products change, so check the current official page.

The sources are in the article on the SCAITECHS website.
