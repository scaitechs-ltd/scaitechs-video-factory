# 4,000 Assets by Friday: Loading Maximo Data With MxLoader, the Free Tool by Bruno Portaluri: narration

Presenter: Mark (AI-generated presenter; the AI-disclosure line follows the hook). Read at about 150 words a minute.
Spoken words: 1822. Estimated runtime with chapter wipes, holds and the 20-second end card: 12:40.
Generated from scenecues.md (single source of truth: the narration there is word for word the same). Speaker labels: MARK = on camera or picture-in-picture; NARRATION = Mark's voice-over; CHALLENGER = viewer-question voice (placeholder name).
Written house style (DB2, ORACLE, SQL SERVER) is spoken through the engine's SSML substitutions.

## Part 1 (338 words, about 2.3 min)

### 0. Hook

**NARRATION:** Wednesday, twenty to five. An email: the new site's four thousand assets need to be in Maximo by Friday, with their locations and specifications. Typing them in would take weeks. A database insert would skip every business rule Maximo has. There's a third way, and it's free.

### 0B. Roadmap

**MARK:** I'm Mark, an AI-generated presenter. The tool is MxLoader, created and maintained by Bruno Portaluri, who gives it to the Maximo community for free. All credit for it is his. We'll cover: what it is, how to connect it to Maximo Application Suite 9.2 with an API key, how a load sheet works, the order to load things in, a location hierarchy load, the traps and side effects, how to reconcile, and how the Friday deadline actually plays out.

### 1. What it is

**NARRATION:** MxLoader is a macro-enabled Excel workbook that reads and writes Maximo data through Maximo's own integration layer. Bruno Portaluri has developed it for more than a decade, following Maximo from the old object structure services, to REST, to API keys in Maximo Application Suite. His recent releases added binary and text file handling, and, in October twenty twenty-six, saved query support. The point is this: every record goes through the same rules as a record typed on screen. Required fields, value lists, status rules, field validation classes. A direct SQL insert skips all of them. That's why a spreadsheet tool can be the safe option. It's slower than SQL, and that's a feature: the time goes into validation you'd otherwise skip. It's free, as-is, and community-supported. Support comes from its author and the community forum, not from IBM. So read the author's user guide and examples for your version before any serious load. They answer most questions before you have them, and his site is where new versions and fixes appear. One practical note: it's a macro workbook, and Office on Windows blocks macros in files downloaded from the internet. Download it only from the author's site, then unblock that one file in its properties, rather than lowering macro security for everything.

## Part 2 (274 words, about 1.8 min)

### 2. Connecting to Maximo Application Suite 9.2

**NARRATION:** Here's what changed with Maximo Application Suite. The old way, a Maximo user name and password sent with each request, doesn't apply to the suite's REST calls. You authenticate with an API key. So: create a dedicated integration user. Give it a security group with only the object structures the load needs. Create an API key for that user, with an expiry date. Then in MxLoader's configuration, choose the REST service and API authentication, and paste the key. The first error most people meet in the suite is about object structure authorisation. Object structure security is switched on by default, and community reports describe custom or copied object structures failing until they're given an authorisation application, and the user's group is granted access to it. The standard API object structures, the ones beginning with MXAPI, work out of the box, subject to security. And treat the key like a password, because it is one. One integration user per purpose. Never an administrator's personal key. Don't leave the key saved in a workbook you email around. Set an expiry. Revoke it when the load is done. And in Maximo Application Suite, practitioners report that object structure permissions are granted through the suite's security group pages, so involve whoever administers the suite, not only the Maximo administrator, a day before you need the access.

**CHALLENGER:** Can't I just use my own administrator key? It's quicker.

**MARK:** Every record you load will carry that key's identity in the audit trail. Four thousand changes signed with your personal name, done with rights far wider than the job needs. A dedicated user takes ten minutes and gives you a clean trail.

## Part 3 (383 words, about 2.6 min)

### 3. Anatomy of a load sheet

**NARRATION:** Each sheet is one load or one query against one object structure. The first row names the object structure and its main object. One cell holds the action. Another holds an optional where clause for queries. The next row holds the attribute names as column headers. And from there down, one record per line. The best habit: query first, load second. Query a few existing records into a fresh sheet and you get the exact columns, formats and codes Maximo expects. Then copy that layout for your load. Query mode is also the safest way to learn: you can't break anything by reading. Child records, like asset specifications, use dotted column names, and the parent's columns repeat on every child line, sorted by the parent key, so the rows group correctly. Of the actions, two cause most of the trouble. AddChange creates or updates. Sync does too, but treats child records differently, and depending on the version and the structure, children missing from your sheet can be removed. Read the author's guide for your version, and test both on a copy before you touch specifications in production.

### 4. Load order

**NARRATION:** Maximo data has dependencies, so load in order. Reference data first: value lists and classifications. Then people and crafts. Then locations, top of the hierarchy first. Then assets, then their specifications and meters. Then items and inventory, job plans, and finally preventive maintenance, which needs almost everything else to exist. Each step gets its own sheet, its own exceptions list, and its own reconciliation. And every step runs in a test system first, from the same files you'll use in production.

### 5. A location hierarchy

**NARRATION:** Let's load a location hierarchy. A synthetic site: three buildings, forty-one floors, six hundred and twelve rooms. Six hundred and fifty-seven locations, with their parents. Sort them by level, and load top-down. If a room arrives before its floor, it fails because the parent doesn't exist yet. The safe way is one pass per level: buildings, then floors, then rooms. Each pass reads the result column before the next one starts. In our example, the first two passes load cleanly. The rooms pass loads five hundred and ninety-eight and rejects fourteen: twelve had a floor code with a trailing space, two had descriptions longer than the field. Fix the source, rerun just those fourteen, done.

## Part 4 (396 words, about 2.6 min)

### 6. Batches and errors

**NARRATION:** Now the settings that decide whether one bad row ruins your evening. The service matters. With the older object structure service, one bad record in a batch can roll back the whole batch. With the REST service, good records are saved and bad ones report their own error, row by row. And the batch size matters. A batch size of one isolates every bad row, at the cost of speed. For a first pass of dirty data, that's what you want. Once the data is clean, batches of fifty to two hundred are much faster. In our synthetic test, four thousand rows took about fifty minutes at one per batch, and about fourteen at fifty. Turn stop-on-error off for bulk passes, and add an error column so every rejected row keeps its message beside it. Then sort by that column, fix the source, and rerun only the failures. Fix the source file, or the next rehearsal brings the error back.

### 7. Traps and side effects

**NARRATION:** Most load failures are preparation failures. Keep three files apart: the source file in the business's own layout, a mapping sheet that says how each source column becomes a Maximo attribute, and the load sheet, generated by a script from the other two. Then every rehearsal produces exactly the same load sheet from the same input, and a corrected source flows straight through. And Excel has opinions. It strips leading zeros from codes that look like numbers. It reads dates in your computer's regional format. It turns long numeric codes into scientific notation. And it keeps trailing spaces nobody can see. Format code columns as text before pasting, use year-month-day dates, and trim everything in the preparation step. Then remember that loading through business rules means business behaviour too. Workflows can start automatically on new records. Escalations can pick them up overnight. Communication templates can email people about four thousand new assets. Autonumbering can override the keys you supplied. And active preventive maintenance can start generating work orders. So list them before the load, agree with the system owner what to pause, and switch it back on afterwards, in writing. Check the overnight jobs too: a cron task that recalculates something for every new asset can turn a ten-minute load into a slow Monday morning for everyone. A common pattern: load records in a non-active status, check them, then change the status in a second pass.

## Part 5 (431 words, about 2.9 min)

### 8. Reconcile

**NARRATION:** A load isn't finished when the macro stops. Reconcile three ways. Count the rows in the source file. Count the successes in the result column. Then use MxLoader in query mode to read the records back from Maximo and count them. All three numbers must agree, or have a written explanation. Then go beyond counts. Compare a sample of records field by field between the source and the query-back sheet, and ask someone on site to check twenty assets against the system. Counts prove nothing was lost. Field checks prove nothing was changed. Keep the result sheets as evidence. The source file, the result sheets with their error columns, and the query-back sheet, dated and filed together, are the audit trail of the load. When someone asks in six months where an asset came from, that folder answers in a minute.

### 9. By Friday

**NARRATION:** So, back to Wednesday. By five, an integration user, a security group and an API key with an expiry. Wednesday evening: the source converted into load sheets by a repeatable script, with a validation pass that returns forty-three problems to the site team before anything is loaded. Thursday morning: a full rehearsal in the test system. Thursday afternoon: fixes. Friday at eight: the production load, with side effects paused. By one o'clock: reconciled three ways and signed. Six hundred and fifty-seven locations, four thousand assets, eleven thousand two hundred specifications. Zero errors in production, because every error happened on Thursday. And zero accidental emails.

**CHALLENGER:** And when is MxLoader the wrong tool?

**MARK:** When the volume runs to hundreds of thousands of rows, use the integration framework's file import or a planned migration tool. When it has to run every night, build a proper interface; a spreadsheet someone runs weekly is an interface without monitoring. And history archives that must keep old statuses and dates belong in a migration design, not a spreadsheet.

### 10. Close

**MARK:** First, a word of thanks. MxLoader exists because Bruno Portaluri builds it and gives it away. Thank you, Bruno. So. A dedicated integration user and an expiring API key on the REST service. Query first to get the layout. Load parents before children. Batches of one for dirty data, an error column, and reruns of only the failures. Pause the side effects in writing. Reconcile three ways. And thank Bruno Portaluri, whose free tool makes Friday possible. Next time: the first ninety days of a contract mobilisation, where loads like this one fit into a plan with gates. The full checklist is in the article on our website, with a link to the author's own site.

**NARRATION:** Thanks for watching.
