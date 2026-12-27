# MySQL and PostgreSQL Routines in the Cloud: A Clean Load Is Not a Passed Test: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 567. Estimated runtime at 150 wpm: 3:47 plus a 20 s end card.

## Part 1 (125 words, about 0.8 min)

### Hook

**NARRATION:** A company moves its database to the cloud on Sunday. No errors. On Monday night, one small job tries to write the delivery list to a file. It fails, and nobody's watching.

**ADA:** I'm Ada, an AI-generated presenter. The company is an invented example. SCAITECHS is independent, and isn't affiliated with ORACLE, Microsoft, Amazon, or the MySQL, MariaDB and PostgreSQL projects.

Here's the message. A clean load isn't a passed test. Call every routine before you move.

### Why code is refused

**ADA:** On your own server, somebody has every right. In a managed service, the provider keeps that role. You're an administrator, but you're not a superuser.

So routines can fail at two moments. Some are refused while you load them. Others load without a sound, and fail when they run.

## Part 2 (231 words, about 1.5 min)

### Ten, three, zero, two

**ADA:** We tried it. This was our own test machine, with invented code and a restricted administrator. It wasn't a cloud service, and each provider adds its own rules.

Our MySQL database had ten code objects. On the first load, all ten were refused.

Most refusals came from the definer, the name of the author that MySQL stores inside the code. We removed those names, and three were still refused. Then we told the server to trust function creators. Zero refused! But that setting removes a safety check, so read the manual before you change it.

Finished? No. Two procedures had loaded well, and failed when we called them. One wrote a file on the server. The other changed a global setting.

PostgreSQL gave us a similar surprise. One procedure loaded, and failed on its first call. It also tried to write a file.

### Don't just delete the author

**ADA:** Now, a warning. Many guides tell you to delete the definer. It works, but it can open a door. In our test, the administrator who loaded the code became the new author. A MySQL routine normally runs with the rights of its author. So everyone who may call it borrows administrator rights.

It's better to create one owner account, with only the rights that the code needs, and to load the code as that account. After the load, take away its right to create routines, and lock it. But if it owns triggers or events, it must keep the TRIGGER and EVENT rights.

## Part 3 (211 words, about 1.4 min)

### Take an inventory

**ADA:** Start with a list. Our free inventory script reads the catalogue, never your business rows. We ran it on PostgreSQL 16 and on MySQL 8.0 and 8.4. Our latest changes were tested on PostgreSQL 16 and MySQL 8.0 only. It wasn't tested on MariaDB, on Aurora or on other versions, so try it on a copy first.

And please take care with the MySQL account. To see triggers and events, it needs rights that can also create them. So use a temporary account, and remove it after the run. Keep the output confidential too.

### Prove it

**ADA:** Then load the schema, without data, into the exact service and version that you plan to buy. Repair the refusals.

Now comes the step that's easy to forget. Call every routine at least once, with test data, and with the application's own role. The administrator hides missing rights.

Let each scheduled job run once, and compare the results with the old server. But never run the same job on two servers at the same time.

### Close

**ADA:** You'll find the script, the refusals and the repairs in the article on the SCAITECHS website.

Loaded is good. Called and checked is better.

**NARRATION:** This is general information, not advice. Test on a copy, and check the rules of your own provider.
