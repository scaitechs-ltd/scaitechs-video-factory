# DB2 With Much SQL PL: Stay on DB2 in the Cloud, or Move to Another Engine?: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; PL = "P L"; HADR = "H A D R"; RDS = "R D S"; AIX = "A I X"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 578. Estimated runtime at 150 wpm: 3:51 plus a 20 s end card.

## Part 1 (193 words, about 1.3 min)

### Hook

**NARRATION:** Imagine a family that moves house. They carry their recipe books to the new kitchen, and they cook the same dinner that evening. Now imagine that someone says, let's also translate every recipe into another language. That's a very different job. And yet, with databases, people often call both jobs "moving to the cloud".

**ADA:** I'm Ada, an AI-generated presenter. The family is an invented example, and so are the other examples in this film. SCAITECHS is independent, and isn't affiliated with IBM, Microsoft, Amazon, Google or ORACLE.

Here's the message. Move the place first. Change the engine only for a reason.

### Two projects

**ADA:** This is about DB2 for Linux, UNIX and Windows. The versions for the mainframe and for IBM i are different products, so treat them as separate projects.

If you keep DB2 and only change the place, your code stays nearly the same. If you change the engine, every procedure is translated and tested again.

In our invented calculation, staying on DB2 takes about five hundred hours for the code and its unit tests. Another engine takes more than two and a half thousand. Your numbers will differ, so measure your own code.

## Part 2 (201 words, about 1.3 min)

### Ways to stay

**ADA:** There are four ways to stay on DB2.

A virtual machine changes the least, but the patches and the night calls stay with you. Check first that IBM supports the combination, and that your licence allows it. Containers make sense when your company already runs that kind of platform.

Amazon RDS for DB2 takes the server work away, but it has limits. For example, AWS supports external stored procedures in Java only. And IBM offers DB2 as a managed service too. Ask IBM in writing which plan fits your database, and which routines it accepts.

### What can go wrong

**ADA:** And why be careful with a new engine? Here's a small test. A procedure copies four orders, and one of them is a duplicate. The DB2 original is written to skip the duplicate and carry on.

We translated that procedure in a quick way, and ran the translation on PostgreSQL 16. It gave no error. It reported one duplicate. And it saved nothing at all! With a small block inside the loop, it saved all three good orders.

To be clear, we ran the PostgreSQL versions. We didn't run the original on DB2. The lesson is simple: test with bad data, not only with good data.

## Part 3 (184 words, about 1.2 min)

### Decide

**ADA:** So, how do you decide? Start with two questions.

Who owns the code? If the database belongs to a packaged product, the supplier's list of supported platforms decides.

Then, is there a reason to leave DB2? Write the reason in one sentence, with a name under it. It may be a licence that ends, people you can't find, or a company standard. If nobody signs, stay.

### Watch the date

**ADA:** One date matters here. IBM ends base support for DB2 11.5 on the thirtieth of April, 2027. Base Edition has already ended. Extended support runs until 2031, and you need to ask IBM for its terms. So check IBM's list before you plan.

Ask about licences as well, including the standby server, and the weeks when both systems run. PostgreSQL has no licence fee, but hosting, support and people still cost money.

### Close

**ADA:** The full comparison is in the article on the SCAITECHS website.

A new place is a move. A new engine is a translation. Know which one you're paying for.

**NARRATION:** This is general information, not advice. Check support and licences with the vendor for your own version.
