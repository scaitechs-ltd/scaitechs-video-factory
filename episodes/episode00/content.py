# Episode 0 content v2.0: Maximo Application Suite 9 Integration, the series in under 4 minutes.
# Source: overview script v2.0 for the article "Maximo Application Suite 9 Integration: the series guide" (scaitechs.com, Insights).
# Narration = captions. Presenter-free: presenter lines are narration, challenger questions are spoken by the narrator and shown as cards.
# All examples are synthetic. From v2.0 this episode is built by the series builder (episodes/_series/series.py), like Episodes 2 to 5.

EP = {
 "name": "Episode00_v2.0", "narration": "Episode00_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
 "title": "Maximo Application Suite 9 Integration: The Series in Under 4 Minutes",
 "series_line": "Maximo Application Suite 9 Integration, Episode 0 of 5.",
 "source": "Episode 0 script v2.0, from the article 'Maximo Application Suite 9 Integration: the series guide' (scaitechs.com, Insights)",
 "hold": 20.0,
 "sections": [
  {"id": "00", "chapter": "Title", "narration":
   "Maximo Application Suite 9 Integration: the series, in under four minutes.",
   "visual": {"kind": "title", "kicker": "Maximo Application Suite 9 Integration · Episode 0 of 5",
              "title": "Maximo Application Suite 9 Integration: The Series in Under 4 Minutes",
              "subtitle": "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"},
   "notes": "Title card (house style). Narrator reads the title."},

  {"id": "01", "chapter": "Cutover weekend", "narration":
   "It's cutover weekend. Manage is live on Maximo Application Suite 9, the smoke tests are green, and everyone goes home. "
   "On Monday, finance has received nothing since Friday. A sequential queue stopped on the first error, "
   "and three days of orders are waiting behind one bad message. Nothing crashed. Nothing alerted. "
   "Every dashboard showed healthy pods, because nobody had thought to watch the queue itself. "
   "The integration simply went quiet, and the first person to notice was a supplier asking about payment.",
   "visual": {"kind": "flow", "heading": "Cutover weekend", "nodes": [
      {"t": "Friday", "b": "Manage live, smoke tests green", "s": "green", "at": "It's cutover weekend"},
      {"t": "Sequential queue", "b": "Stopped on the first error", "s": "red", "at": "A sequential queue stopped"},
      {"t": "Monday", "b": "Three days of orders waiting behind one bad message", "s": "amber", "at": "three days of orders"},
      {"t": "Nothing alerted", "b": "Dashboards watched pods, not the queue", "s": "navy", "at": "Nothing alerted"}],
      "band": {"t": "The integration simply went quiet", "b": "The first to notice: a supplier asking about payment (synthetic example)", "s": "dashed", "at": "The integration simply went quiet"}}},

  {"id": "02", "chapter": "Why integration goes quiet", "bar": "Why integration goes quiet", "narration":
   "The application moves as one planned project. Integrations move one partner at a time, each with its own release cycle and its own idea of success. "
   "The framework concepts carry over from Maximo 7.6.1, but almost everything underneath changes: "
   "authentication, certificates, queues and server addresses. Keys replace old passwords. Certificates move out of the old trust store. "
   "Outbound calls leave from new addresses that partners have never allow-listed. "
   "And the people who built the original interfaces have often moved on. "
   "Integration is rarely anyone's whole job, so it gets attention only when something stops. "
   "A question we often hear: if nothing crashes, how would we even know? "
   "You wouldn't, unless you designed for it. That's what this series is about.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Why integration goes quiet", "end": "A question we often hear", "cols": 3, "items": [
        {"t": "One planned project", "b": "The application moves together", "s": "navy", "at": "The application moves"},
        {"t": "Partner by partner", "b": "Own release cycle, own idea of success", "s": "amber", "at": "Integrations move one partner"},
        {"t": "Authentication", "b": "Keys replace old passwords", "at": "Keys replace old passwords"},
        {"t": "Certificates", "b": "Out of the old trust store", "at": "Certificates move out"},
        {"t": "Server addresses", "b": "New egress, never allow-listed", "at": "Outbound calls leave"},
        {"t": "The builders moved on", "b": "Integration is rarely anyone's whole job", "s": "grey", "at": "the people who built"}]},
      {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "If nothing crashes, how would we know?", "b": "", "s": "blue", "at": "if nothing crashes"},
        {"t": "Only if you designed for it", "b": "That's what this series is about", "s": "navy", "at": "You wouldn't"}]}]}},

  {"id": "03", "chapter": "The series map", "narration":
   "Five practical episodes, in the order you'll meet the problems. "
   "Episode one: MIF, REST API or MxLoader. Decide synchronous or asynchronous first, and the route usually follows. "
   "Episode two: integration patterns that hold up, from queues and Kafka to error handling, reprocessing and idempotency. "
   "A question we often hear: is security its own episode? It is. "
   "Episode three: secure data exchange, with gateways, least-privilege integration users, keys with an owner and an expiry, and certificate chains. "
   "Episode four: lightweight governance, an interface catalogue and a short change board people actually use. "
   "And episode five: what breaks between Maximo 7.6.1 and Maximo Application Suite 9, "
   "and how to assess every interface before you fix the cutover date. "
   "Before you fix the date? That's not how most plans work. "
   "Which is exactly why so many cutover weekends end like the one we started with.",
   "visual": {"kind": "cards", "heading": "Maximo Application Suite 9 Integration: the series", "cols": 3, "items": [
      {"t": "Episode 1", "b": "MIF, REST API or MxLoader: synchronous or asynchronous first", "at": "Episode one"},
      {"t": "Episode 2", "b": "Integration patterns that hold up: queues, Kafka, errors, idempotency", "at": "Episode two"},
      {"t": "Security?", "b": "Its own episode", "s": "blue", "at": "is security its own episode"},
      {"t": "Episode 3", "b": "Secure data exchange: gateways, least privilege, keys, certificate chains", "at": "Episode three"},
      {"t": "Episode 4", "b": "Lightweight governance: catalogue and a short change board", "at": "Episode four"},
      {"t": "Episode 5", "b": "What breaks from Maximo 7.6.1.2: assess before you fix the date", "s": "navy", "at": "And episode five"}]}},

  {"id": "04", "chapter": "What good looks like", "narration":
   "By the end, every interface should have a route and a reason, a named owner, monitoring where it matters, "
   "and a regression test that runs after every update. "
   "An integration landscape you can explain, test and hand over with confidence. "
   "And when a partner rings on a Monday morning, someone can answer in minutes, not days.",
   "visual": {"kind": "check", "heading": "What good looks like", "items": [
      {"t": "A route and a reason for every interface", "at": "a route and a reason"},
      {"t": "A named owner", "at": "a named owner"},
      {"t": "Monitoring where it matters", "at": "monitoring where it matters"},
      {"t": "A regression test after every update", "at": "a regression test"},
      {"t": "Answers in minutes, not days", "s": "navy", "at": "someone can answer in minutes"}]}},

  {"id": "05", "chapter": "How to use the series", "narration":
   "Each episode comes with a full article at scaitechs.com: comparison tables, request examples, scenarios and a checklist. "
   "Watch for the reasoning, then keep the article open as you review your own interfaces. "
   "A question we often hear: who's it for? "
   "Architects, integration developers, and the programme managers who have to put a date on the plan.",
   "visual": {"kind": "window", "title": "www.scaitechs.com/insights (mock-up)", "rows": [
      {"t": "Comparison tables", "b": "", "at": "comparison tables"},
      {"t": "Request examples", "b": "", "at": "request examples"},
      {"t": "Scenarios and a checklist", "b": "", "at": "scenarios and a checklist"},
      {"t": "Who it is for", "b": "Architects · integration developers · programme managers", "s": "navy", "at": "Architects, integration developers"}],
      "side": [
      {"t": "Watch", "b": "For the reasoning", "s": "navy", "at": "Watch for the reasoning"},
      {"t": "Keep the article open", "b": "As you review your own interfaces", "s": "green", "at": "keep the article open"}]}},

  {"id": "06", "chapter": "Close", "narration":
   "Start with episode one, and subscribe to follow the series. "
   "The voice is AI-generated, and all examples are synthetic.",
   "visual": {"kind": "end", "title": "Start with Episode 1",
              "subtitle": "Every episode in the playlist and at www.scaitechs.com · MxLoader by Bruno Portaluri",
              "next": "Episode 1: MIF, REST API or MxLoader in Maximo Application Suite 9"},
   "notes": "End card: start with Episode 1, subscribe, author block. Disclaimer spoken. 20 s hold for YouTube end-screen elements."},
 ]}
