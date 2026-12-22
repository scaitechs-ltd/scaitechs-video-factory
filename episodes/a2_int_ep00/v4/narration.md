# Maximo Application Suite 9 Integration: the series in four minutes: narration (presenter Mark)

Spoken script, derived word for word from scenecues.md. Speaker labels: NARRATION and MARK = Mark (AI-generated presenter); CHALLENGER = placeholder viewer voice (name to be confirmed). Timing at 150 words a minute.

## Part 1 (229 words, about 1:32)

**NARRATION:** Every pod is green. The smoke tests passed. And since Saturday night, not one order has reached finance. Here's how that happens, and how this series stops it.

**MARK:** I'm Mark, an AI-generated presenter. Picture a cutover weekend. Manage is live on Maximo Application Suite 9, every check has passed, and the team goes home on Saturday evening. Monday, eight in the morning. Finance has nothing. One malformed message stopped a sequential queue at twelve minutes past nine on Saturday night, and fourteen hundred orders have been waiting behind it ever since. Nothing crashed. Nothing alerted. The dashboards watched the pods, and nobody watched the queue.

**NARRATION:** The integration framework you know survives the move: object structures, enterprise services, publish channels. What changes is everything around it. Passwords in request headers give way to API keys. Partner certificates move into the workspace trust store. Outbound calls leave from new cluster addresses that no partner has allow-listed. And custom Java has to be rebuilt for the new Java level: Java twenty-five in the latest releases. Here's a header many older clients still send. It looks like a secret. It's only Base64, anyone can decode it, and the new platform refuses it. And every partner moves on its own timetable, not yours. Some can change in a week. Others need a quarter, a contract variation and their own change board.

## Part 2 (256 words, about 1:42)

**NARRATION:** Data now reaches Manage through five doors. The REST API, for calls that need an answer now. Integration framework queues, for work that can wait its turn. Kafka topics, for high volume and replay. File imports, for loads and spreadsheets. And new in nine point two, a model context protocol server that lets AI agents read and act in Manage. That last door matters. An AI agent with a key is an integration user, and it needs the same owner, limits and audit trail as any other. Give it its own key, never a person's. In our synthetic inventory, the list said twenty. Logs and a few conversations brought it to thirty-four. That gap is where Go-Live goes wrong. Five episodes, in the order the problems arrive. Choosing between MIF, REST and MxLoader, and the HTTP two hundred that hides three failed records. Patterns that hold up, and why Kafka never deletes your message: it forgets it. Secure exchange, and the four-year-old key nobody can find the owner of. Governance, and the morning twenty interfaces became thirty-four. And what breaks in the move, starting with the caller nobody listed.

**CHALLENGER:** Can't we just test all of it at the end?

**MARK:** You can test at the end. You can't fix at the end. Partners need weeks to change a key, a URL or a certificate. So plan each partner as its own small migration: old route, test route, new route, and a date to switch. Which means the inventory starts now, not in testing.

## Part 3 (159 words, about 1:04)

**NARRATION:** Now run the same weekend again, with the work done. Same partner, same bad message, same Saturday night. By the end of the series, every interface should have five answers. A route, with a reason. A named owner. An alert on the queue, not just the pod. A key with an expiry date. And a regression test that runs after every update. Then the same Saturday night looks different. The alert fires three minutes after the bad message, someone moves it aside, and three orders wait instead of fourteen hundred.

**MARK:** Start with the first episode. It begins with one question that decides almost every integration route: who is waiting for the answer? Keep the guide open beside your own interface list as you watch. Bring the list, your access logs, and one hour a week.

**NARRATION:** Thanks for watching. The presenter and voice are AI-generated, and every example is synthetic. Check IBM's documentation and test in your own environment.

**Total:** 644 words, about 4:17 at 150 words a minute, plus a 20-second end card.
