# Video 01 content v4.0: MIF, REST API or MxLoader in Maximo Application Suite 9: Synchronous vs Asynchronous, the Full Guide.
# Source: long-video script v2.0 (remake) for the article "MIF, REST API or MxLoader in Maximo Application Suite 9" (scaitechs.com, Insights).
# Factory version 4.0 follows the v3.x renders of this video; the remake script is numbered v2.0 in its own series.
# Narration = captions. Presenter-free: presenter lines are narration, challenger questions are spoken by the narrator and shown as cards.
# MxLoader is a free tool by Bruno Portaluri, credited on screen; generic spreadsheet mock-ups only. All examples are synthetic.
# From v4.0 this video is built by the series builder (episodes/_series/series.py), like Episodes 2 to 5.

EP = {
 "name": "Video01_v4.0", "narration": "Video01_Narration_v4.0", "version": "4.0", "date": "20 December 2026",
 "title": "MIF, REST API or MxLoader in Maximo Application Suite 9: Synchronous vs Asynchronous, the Full Guide",
 "series_line": "Maximo Application Suite 9 Integration, Episode 1 of 5.",
 "source": "Video 01 remake script v2.0, from the article 'MIF, REST API or MxLoader in Maximo Application Suite 9: Synchronous vs Asynchronous, the Full Guide' (scaitechs.com, Insights)",
 "hold": 20.0,
 "sections": [
  {"id": "00", "chapter": "Title", "narration":
   "MIF, the REST API, or MxLoader, in Maximo Application Suite 9. Synchronous versus asynchronous: the full guide.",
   "visual": {"kind": "title", "kicker": "Maximo Application Suite 9 Integration · Episode 1 of 5",
              "title": "MIF, REST API or MxLoader in Maximo Application Suite 9",
              "subtitle": "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"},
   "notes": "Title card (house style). Subtitle line of the script: synchronous vs asynchronous, the full guide. Narrator reads the title."},

  {"id": "01", "chapter": "Two failures nobody chose", "bar": "Two failures nobody chose", "narration":
   "Monday morning. A purchase order revision fails validation on a sequential queue. "
   "The queue stops, exactly as designed, and every order behind it waits. Nobody is alerted. "
   "Elsewhere, a portal times out after a REST call that actually succeeded. It retries, and Maximo now holds two identical service requests. "
   "Neither failure is a bug. Each one is a design choice that nobody made on purpose. "
   "A question we often hear: so this is really a technology choice: MIF, REST, or a spreadsheet? "
   "It looks like one. It's really a design choice: does the caller wait for the answer, and who fixes a failure? "
   "Get that right, and the route follows.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "flow", "heading": "Failure one: a sequential queue stops", "end": "Elsewhere", "nodes": [
        {"t": "Message 1", "b": "Processed", "s": "green"},
        {"t": "Message 2", "b": "Purchase order revision fails validation", "s": "red", "at": "A purchase order revision"},
        {"t": "Messages 3 and 4", "b": "Waiting", "s": "grey", "at": "every order behind it waits"},
        {"t": "Alerts sent", "b": "None", "s": "amber", "at": "Nobody is alerted"}]},
      {"kind": "window", "title": "Customer portal (mock-up)", "start": "Elsewhere", "end": "A question we often hear", "rows": [
        {"t": "Request timed out", "b": "The call actually succeeded", "s": "red", "at": "a portal times out"},
        {"t": "Retrying", "b": "The same request is sent again", "s": "amber", "at": "It retries"},
        {"t": "SR-10431 · SR-10432  Leaking valve in plant room", "b": "Two identical service requests (synthetic)", "s": "amber", "at": "two identical service requests"}],
        "side": [{"t": "Neither is a bug", "b": "A design choice nobody made on purpose", "s": "navy", "at": "Neither failure is a bug"}]},
      {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "A technology choice?", "b": "MIF, REST, or a spreadsheet", "s": "blue", "at": "this is really a technology choice"},
        {"t": "A design choice", "b": "Does the caller wait? Who fixes a failure? Then the route follows", "s": "navy", "at": "It's really a design choice"}]}]}},

  {"id": "02", "chapter": "Three doors, one object structure", "bar": "Three doors, one object structure", "narration":
   "None of these routes is new. The Maximo Integration Framework arrived in Maximo 7.1. "
   "The JSON API, which is the REST API of Maximo Application Suite 9, arrived in Maximo 7.6.0.2. "
   "And MxLoader, the free Excel tool created by Bruno Portaluri, has been many teams' everyday loading tool for years. "
   "What Maximo Application Suite 9 changes is the platform around them. "
   "The JMS provider now runs inside the cluster, so partners can't write to its queues directly. "
   "MAXAUTH headers and basic authentication are blocked for API calls, and API keys tied to a Manage user take their place. "
   "The most useful idea to carry forward is that all three routes end in the same place: the object structure. "
   "Because they share it, the same business rules and automation scripts run whichever door the data uses. "
   "Three design rules follow. Build one object structure per interface, copied from the shipped MXAPI structures, never edited in place. "
   "Give every partner its own integration user and API key, so revoking one never breaks another. "
   "And keep validation in the object structure or a script, so changing route never changes behaviour.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "flow", "heading": "Three front doors, one object structure", "end": "Three design rules follow", "nodes": [
        {"t": "MIF", "b": "Maximo Integration Framework", "at": "The Maximo Integration Framework arrived"},
        {"t": "REST API", "b": "The JSON API", "at": "The JSON API"},
        {"t": "MxLoader", "b": "Free Excel tool by Bruno Portaluri", "at": "And MxLoader"},
        {"t": "Object structure", "b": "Same business rules and automation scripts", "s": "navy", "at": "the same place: the object structure"}],
        "band": {"t": "What changes is the platform around them", "b": "JMS inside the cluster · MAXAUTH and basic authentication blocked · API keys per Manage user", "s": "dashed", "at": "What Maximo Application Suite 9 changes"}},
      {"kind": "cards", "heading": "Three design rules", "start": "Three design rules follow", "cols": 3, "items": [
        {"t": "1. One object structure per interface", "b": "Copied from MXAPI, never edited in place", "at": "Build one object structure"},
        {"t": "2. One integration user and API key per partner", "b": "Revoking one never breaks another", "at": "Give every partner"},
        {"t": "3. Validation in the structure or a script", "b": "Changing route never changes behaviour", "s": "navy", "at": "keep validation"}]}]}},

  {"id": "03", "chapter": "Synchronous: the REST API in practice", "bar": "Synchronous REST in practice", "narration":
   "Synchronous means the caller waits on one connection until the work is done, then receives the result or the error. "
   "In Maximo, that's REST API calls, object structure services and invocation channels. "
   "Post an asset with an API key from a vault, and Manage validates, saves and answers 201, with the new record's location. "
   "One connection, one answer, and the caller owns every retry. "
   "Now the trap. A bulk call sends many records in one request. "
   "IBM's REST guide is explicit: unless the JSON itself is malformed, a bulk call returns two hundred. "
   "Business failures are reported item by item inside the response. "
   "So a test that checks only the HTTP status will pass while records are missing. Read every item. "
   "Two more habits. A patch that includes a child array can remove the children you didn't send; the merge patch type adds and updates instead. "
   "And ask only for what you need: lean, an explicit select list, and paging, on every query. "
   "A question we often hear: and the duplicate service request from the opening? "
   "Make the create idempotent. The portal passes its own reference in a unique field, "
   "so a retry after a time-out finds the record instead of creating a second one.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "window", "title": "Synchronous REST (synthetic)", "end": "Two more habits", "rows": [
        {"t": "POST /maximo/api/os/mxapiasset?lean=1", "b": "Header  apikey: <vault> · JSON body", "at": "Post an asset"},
        {"t": "201 Created", "b": "Location: the new record", "s": "green", "at": "answers 201"},
        {"t": "x-method-override: BULK  →  200 OK", "b": "Unless the JSON is malformed", "s": "green", "at": "a bulk call returns two hundred"},
        {"t": "_responsedata: Error, Site NOSITE is not valid", "b": "One item inside the 200 failed", "s": "red", "at": "Business failures are reported"}],
        "side": [
        {"t": "The caller owns every retry", "b": "One connection, one answer", "s": "navy", "at": "the caller owns every retry"},
        {"t": "Read every item", "b": "Never trust the HTTP status alone", "s": "red", "at": "Read every item"}]},
      {"kind": "cards", "heading": "Two more habits, and the duplicate", "start": "Two more habits", "cols": 3, "items": [
        {"t": "PATCH with a child array", "b": "Children not sent can be deleted. Use patchtype MERGE", "s": "amber", "at": "A patch that includes a child array"},
        {"t": "Ask only for what you need", "b": "lean, explicit select, paging", "at": "ask only for what you need"},
        {"t": "Idempotent create", "b": "Portal reference in a unique field: a retry finds the record", "s": "green", "at": "Make the create idempotent"}]}]}},

  {"id": "04", "chapter": "Asynchronous: queues, Kafka and file import", "bar": "Asynchronous: queues, Kafka, file import", "narration":
   "Asynchronous means the message is accepted and stored first, then processed later. "
   "Enterprise services writing to inbound queues, publish channels, Kafka topics, and REST file imports sent with the async option. "
   "The sender gets an acknowledgement, not a result. "
   "Errors surface inside Maximo, where an administrator fixes the data and reprocesses, without the sender resending. "
   "Then choose the queue type. Sequential queues keep order and stop at the first error. "
   "Continuous queues process in parallel and move failures aside. "
   "Continuous outbound queues have been officially supported since Manage 8.7. "
   "Kafka supports both, but processed messages aren't deleted; they leave when retention expires, so retention becomes a governance setting. "
   "And the REST API has an asynchronous side. A large file posted with async equals one is accepted at once; "
   "the API file import cron task processes it later. "
   "You poll a status URL for totals, and download an error file holding only the failed rows. Fix them, and import again under a new name. "
   "A question we often hear: so which is synchronous: MIF or REST? "
   "Both can be either. What matters is the processing model, not the product name.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "flow", "heading": "Accepted now, processed later", "end": "Then choose the queue type", "nodes": [
        {"t": "Sender", "b": "Gets an acknowledgement, not a result", "at": "The sender gets an acknowledgement"},
        {"t": "Inbound queue", "b": "Stored first", "at": "accepted and stored first"},
        {"t": "Consumer", "b": "Processed later", "at": "Enterprise services writing"},
        {"t": "Message Reprocessing", "b": "Administrator fixes and reprocesses", "s": "amber", "at": "Errors surface inside Maximo"}]},
      {"kind": "cards", "heading": "Choose the queue type", "start": "Then choose the queue type", "end": "And the REST API has an asynchronous side", "cols": 3, "items": [
        {"t": "Sequential", "b": "One at a time, in order; stops at an error", "s": "amber", "at": "Sequential queues keep order"},
        {"t": "Continuous", "b": "Parallel; failures moved aside. Outbound since Manage 8.7", "s": "blue", "at": "Continuous queues process"},
        {"t": "Kafka", "b": "Both; not deleted when processed: retention is governance", "s": "navy", "at": "Kafka supports both"}]},
      {"kind": "window", "title": "Asynchronous file import (synthetic)", "start": "And the REST API has an asynchronous side", "rows": [
        {"t": "POST ...mxapilocation?action=importfile&async=1&name=locations_wave2", "b": "Accepted at once", "at": "A large file posted"},
        {"t": "Cron task  APIFILEIMPORT", "b": "Processes it later", "at": "the API file import cron task"},
        {"t": "Status URL: totals · error file: failed rows only", "b": "Fix them, import again under a new name", "s": "green", "at": "You poll a status URL"}],
        "side": [{"t": "MIF or REST: which is synchronous?", "b": "Both can be either: the processing model matters", "s": "navy", "at": "Both can be either"}]}]}},

  {"id": "05", "chapter": "Where MxLoader fits", "narration":
   "MxLoader, by Bruno Portaluri, is an Excel workbook that reads and writes Maximo records row by row and shows each row's result in the sheet. "
   "It drives the same object structures, so every row passes the same business rules as an interface message. "
   "In Maximo Application Suite 9, you connect it over REST with an API key. "
   "It's excellent for cutover and wave loads, bulk corrections by administrators, test data, and reconciliation extracts. "
   "It's the wrong tool for anything unattended, scheduled or under formal audit. "
   "And watch for this: if a sheet runs every week, it has quietly become an interface. Give it a catalogue row and a proper design. "
   "Keep sheets under version control, named by wave and date, and run them as a dedicated user with its own key.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "window", "title": "Spreadsheet loader (generic mock-up, synthetic rows)", "end": "It's excellent for", "rows": [
        {"t": "LOC-1001  Plant room B1", "b": "Result: OK", "s": "green", "at": "reads and writes Maximo records"},
        {"t": "LOC-1002  Plant room B2", "b": "Result: OK", "s": "green", "at": "shows each row's result"},
        {"t": "LOC-1003  Roof plant", "b": "Result: error, invalid site", "s": "red", "at": "the same business rules"}],
        "side": [{"t": "MxLoader", "b": "Free tool by Bruno Portaluri · REST with an API key", "s": "navy", "at": "you connect it over REST"}],
        "note": "Generic mock-up, not the real workbook"},
      {"kind": "cards", "heading": "Use it for, not for", "start": "It's excellent for", "cols": 3, "items": [
        {"t": "Use it for", "b": "Wave loads, bulk corrections, test data, reconciliation extracts", "s": "green", "at": "It's excellent for"},
        {"t": "Not for", "b": "Unattended, scheduled or formally audited work", "s": "red", "at": "the wrong tool"},
        {"t": "A weekly sheet is an interface", "b": "Catalogue row, version control, dedicated user and key", "s": "navy", "at": "if a sheet runs every week"}]}]}},

  {"id": "06", "chapter": "Pitfalls and the tests that prove them", "bar": "Pitfalls and tests", "narration":
   "Every route fails in its own way. REST fails loudly, at the caller. MIF fails quietly, inside Maximo. "
   "And MxLoader fails when a manual tool is treated as an interface. "
   "So every pitfall gets a test. The same create sent twice must produce one record. A merge must keep existing children. "
   "A bulk of a hundred with three invalid must report exactly three item errors. A revoked key must be refused with 401. "
   "A sequential queue must stop at a bad message, alert, and resume after the fix. "
   "A slow invocation channel must time out with a clear message, never freeze the screen. "
   "And Kafka lag must alert before retention becomes a risk. "
   "Sixteen tests in all. Keep them in a Postman collection, run them with Newman after every update, and keep the results as evidence. "
   "If the suite doesn't run automatically, it won't run at all. "
   "A question we often hear: who owns all this once the project team leaves? "
   "Name three owners on day one: who watches queues and errors, who rotates API keys, and who runs the regression suite.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Every route fails in its own way", "end": "So every pitfall gets a test", "cols": 3, "items": [
        {"t": "REST", "b": "Fails loudly, at the caller", "s": "red", "at": "REST fails loudly"},
        {"t": "MIF", "b": "Fails quietly, inside Maximo", "s": "amber", "at": "MIF fails quietly"},
        {"t": "MxLoader", "b": "Fails when a manual tool is treated as an interface", "s": "amber", "at": "MxLoader fails"}]},
      {"kind": "check", "heading": "Every pitfall gets a test", "start": "So every pitfall gets a test", "end": "A question we often hear", "items": [
        {"t": "T03 duplicate create: one record", "at": "The same create sent twice"},
        {"t": "T04 MERGE keeps existing children", "at": "A merge must keep"},
        {"t": "T05 bulk of 100 with 3 invalid: 3 item errors", "at": "A bulk of a hundred"},
        {"t": "T06 revoked key refused with 401", "at": "A revoked key"},
        {"t": "T08 sequential stop, alert, resume", "at": "A sequential queue must stop"},
        {"t": "T11 slow invocation channel times out cleanly", "at": "A slow invocation channel"},
        {"t": "T12 Kafka lag alerts before retention risk", "at": "Kafka lag must alert"},
        {"t": "Sixteen tests: Postman collection, Newman after every update", "s": "navy", "at": "Sixteen tests in all"}]},
      {"kind": "cards", "heading": "Three owners from day one", "start": "A question we often hear", "cols": 3, "items": [
        {"t": "Queues and errors", "b": "Who watches them", "at": "who watches queues"},
        {"t": "API keys", "b": "Who rotates them", "at": "who rotates API keys"},
        {"t": "Regression suite", "b": "Who runs it", "s": "navy", "at": "who runs the regression suite"}]}]}},

  {"id": "07", "chapter": "The decision guide", "narration":
   "Four questions settle most interfaces. One: is it a one-off, or run by an administrator? "
   "Then MxLoader, or REST file import for very large files. "
   "Two: does the caller need the result now, and can it retry and handle errors? "
   "Then the REST API, synchronously, with bulk for batches and idempotent keys. "
   "Three: must changes to the same record keep their order? Then a sequential queue, ideally one per partner. "
   "Four: high volume or bursts? Then a continuous queue or Kafka, with an error queue and reprocessing. "
   "If none applies, prefer REST for new work, and keep MIF that already works. "
   "Then write the four answers into the interface specification, so the choice can be reviewed when volumes or partners change.",
   "visual": {"kind": "cards", "heading": "The decision guide", "cols": 3, "items": [
      {"t": "1. One-off or administrator-run?", "b": "MxLoader, or REST file import for very large files", "at": "One: is it a one-off"},
      {"t": "2. Result needed now?", "b": "REST API, synchronous: bulk for batches, idempotent keys", "at": "Two: does the caller"},
      {"t": "3. Order per record?", "b": "Sequential queue, ideally one per partner", "at": "Three: must changes"},
      {"t": "4. High volume or bursts?", "b": "Continuous queue or Kafka, error queue, reprocessing", "at": "Four: high volume"},
      {"t": "None applies?", "b": "REST for new work; keep MIF that already works", "s": "grey", "at": "If none applies"},
      {"t": "Write it down", "b": "Four answers in the interface specification", "s": "navy", "at": "write the four answers"}]}},

  {"id": "08", "chapter": "Hybrid landscapes and three scenarios", "bar": "Hybrid landscapes", "narration":
   "Real landscapes mix all three. The pattern that works is synchronous at the edge, and asynchronous at the core. "
   "Users and portals get immediate answers, while heavy flows to finance and ERP run through queues or Kafka, "
   "where outages and replays never touch a user. "
   "Three synthetic scenarios. Work order costs must reach finance in approval order, so they use a publish channel on a sequential queue, "
   "with an alert when the oldest message is older than fifteen minutes. "
   "A building management system sends thousands of meter readings an hour. "
   "Those go to a continuous queue or Kafka, so one bad reading never blocks the others. "
   "And during a move from Maximo 7.6.1.2, reference data loads in MxLoader waves, "
   "while a very large asset file goes through asynchronous file import. Every wave ends with a signed-off sheet and an error file. "
   "A question we often hear: is there ever a good reason for the user to wait on a partner? "
   "Rarely, but yes: a budget check before approving a requisition. "
   "That's an invocation channel with a short time-out and a clear message, so a slow finance system can never freeze the approval screen.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Synchronous at the edge, asynchronous at the core", "end": "Three synthetic scenarios", "cols": 3, "items": [
        {"t": "Edge: synchronous", "b": "Portal and field app get immediate answers", "s": "blue", "at": "synchronous at the edge"},
        {"t": "Core: asynchronous", "b": "Finance, ERP, meters through queues or Kafka", "s": "navy", "at": "asynchronous at the core"},
        {"t": "Below: MxLoader", "b": "Administrator loads", "s": "grey", "at": "outages and replays never touch a user"}]},
      {"kind": "cards", "heading": "Three synthetic scenarios", "start": "Three synthetic scenarios", "end": "A question we often hear", "cols": 3, "items": [
        {"t": "Finance costs", "b": "Sequential queue; alert when the oldest message is older than 15 minutes", "at": "Work order costs must reach finance"},
        {"t": "Meter readings", "b": "Thousands an hour: continuous queue or Kafka", "at": "A building management system"},
        {"t": "Cutover", "b": "MxLoader waves, async file import; signed-off sheet and error file per wave", "at": "during a move from Maximo 7.6.1.2"}]},
      {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "Should a user ever wait on a partner?", "b": "", "s": "blue", "at": "is there ever a good reason"},
        {"t": "Rarely: a budget check", "b": "Invocation channel, short time-out, clear message", "s": "navy", "at": "a budget check"}]}]}},

  {"id": "09", "chapter": "Close", "narration":
   "Decide the processing model first, then the route. Never trust a bulk two hundred. And name three owners before go-live. "
   "The full guide, with every request example, the sixteen tests and a free route estimator, is at scaitechs.com, in Insights. "
   "Next in the series: integration design patterns that hold up in Maximo Application Suite 9. "
   "Thanks for watching. The voice in this video is AI-generated. "
   "Examples are synthetic; always validate with the vendor's documentation and your own testing.",
   "visual": {"kind": "end", "title": "MIF, REST API or MxLoader in Maximo Application Suite 9",
              "subtitle": "Read the full guide at www.scaitechs.com/insights · MxLoader is a free tool by Bruno Portaluri, not affiliated with SCAITECHS LTD",
              "next": "Episode 2: Integration Patterns That Hold Up"},
   "notes": "End card: title, guide link, MxLoader credit, next episode, author block. Disclaimer spoken. 20 s hold for YouTube end-screen elements."},
 ]}
