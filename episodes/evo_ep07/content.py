# MRI Evolution Deep Dives, Episode 7: Mobile Working With MRI Evolution Go.
# Source of truth: scaitechs.com article "Mobile Working With MRI Evolution Go and a Microsoft Power BI Technician Dashboard" (mobile part). Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("EVO", 7, "Article 'Mobile Working With MRI Evolution Go and a Microsoft Power BI Technician Dashboard' (scaitechs.com, Insights), mobile working")
EP["summary"] = "Mobile working around MRI Evolution: what MRI publishes about mobile, what public reviews suggest, and the basics that matter most: devices and sync, simple job screens, status discipline, structured completion and training."
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-go-technician-dashboard"
EP["tags"] = "#MRIEvolution #MobileWorkforce #FieldService #CAFM #FacilitiesManagement"
EP["sections"] = [
 title_sec("EVO", 7),

 {"id": "01", "chapter": "Where Work Gets Done", "bar": "Field work", "narration":
  "Engineers do not sit at desks. For a facilities operation, the mobile experience is where planned and reactive work actually gets done, and where data quality is won or lost. "
  "This episode looks at mobile working around MRI Evolution, what public sources say about it, and the basics that matter most. The next episode adds one complementary idea: a read-only technician dashboard.",
  "visual": {"kind": "cards", "heading": "Where work gets done", "items": [
     {"t": "Field, not desk", "b": "Planned and reactive work", "s": "blue", "at": "Engineers do not sit at desks"},
     {"t": "Data quality", "b": "Won or lost on the device", "s": "amber", "at": "where data quality is won or lost"}]}},

 {"id": "02", "chapter": "What MRI Publishes About Mobile", "bar": "What MRI publishes", "narration":
  "MRI Software's product page describes a Digital Workforce capability giving field staff access to the information and documentation needed to complete assignments, including when working offline. "
  "The public app store listing for the MRI Evolution Go app describes a cloud-based platform for enterprise mobile processes, built in a web management portal, supporting smartphones, tablets and bring-your-own-device, with template processes. "
  "The UK G-Cloud listing notes that the web application works on mobile devices, and that separate native apps cover tasks such as call logging, room booking and asset verification, not intended to replicate the desktop service.",
  "visual": {"kind": "cards", "heading": "Public sources on mobile", "items": [
     {"t": "Digital Workforce", "b": "Information and documents, offline too", "s": "blue", "at": "a Digital Workforce capability"},
     {"t": "MRI Evolution Go", "b": "Processes built in a web portal · phones, tablets, own devices", "s": "blue", "at": "the MRI Evolution Go app"},
     {"t": "G-Cloud listing", "b": "Native apps for calls, rooms, asset verification", "at": "The UK G-Cloud listing"}]}},

 {"id": "03", "chapter": "What Public Reviews Suggest", "bar": "Public reviews", "narration":
  "Public review sites give a rough sense of sentiment, with the caveat that reviews are few, self-selected and may refer to older versions. "
  "When we checked in December 2026, reviewers generally praised flexibility, configuration and support, while recurring criticisms touched on the mobile experience, sync and reporting. "
  "Inference: some users feel the mobile experience lags the desktop, and there is appetite for a simpler, at-a-glance view of an engineer's own work. We treat that as a signal worth designing for, not a verdict on the product.",
  "visual": {"kind": "cards", "heading": "Public reviews: a signal, not a verdict", "items": [
     {"t": "Few and self-selected", "b": "May refer to older versions", "s": "amber", "at": "reviews are few, self-selected"},
     {"t": "Praised", "b": "Flexibility · configuration · support", "s": "green", "at": "generally praised flexibility"},
     {"t": "Criticised", "b": "Mobile experience · sync · reporting", "s": "amber", "at": "recurring criticisms"}],
     "note": "Inference, from public reviews checked in December 2026"}},

 {"id": "04", "chapter": "Getting the Basics Right", "bar": "The basics", "narration":
  "Before adding anything, get the fundamentals right. In our view these matter more than any dashboard. "
  "Device and connectivity: test in basements, plant rooms and remote sites, confirm how offline working behaves and how quickly updates sync. "
  "Simple job screens: what, where, which asset, what priority and what to record, without scrolling through irrelevant fields. "
  "Status discipline: arrival and completion recorded on site, in real time, because SLA reporting depends on it. "
  "Structured completion: codes, readings and photographs, not just free text. "
  "And training and feedback: a short field guide, a named contact, and a channel for engineers to report problems.",
  "visual": {"kind": "check", "heading": "The basics of mobile working", "items": [
     {"t": "Devices and connectivity tested", "at": "Device and connectivity"},
     {"t": "Simple job screens", "at": "Simple job screens"},
     {"t": "Status discipline, on site, in real time", "s": "blue", "at": "Status discipline"},
     {"t": "Structured completion", "at": "Structured completion"},
     {"t": "Training and feedback", "at": "training and feedback"}]}},

 {"id": "05", "chapter": "Questions an App Is Not Built For", "bar": "Beyond one job", "narration":
  "Engineers and supervisors repeatedly ask a handful of questions. What is on my list today and this week? What is overdue, and how overdue? Which statutory tasks are due at my sites? How am I doing on response and first-time fix? Which assets keep failing? "
  "A mobile app is built for doing work one job at a time, so it is not always the best place to answer questions across many jobs. "
  "MRI Software's public material on MRI Evolution v7 mentions dashboards and an AI assistant; evaluate those first. Where they do not fit, a read-only Microsoft Power BI view can help, alongside the app, never replacing it. That is the next episode.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Questions engineers ask", "end": "A mobile app is built", "items": [
       {"t": "What is on my list?", "at": "What is on my list"},
       {"t": "What is overdue?", "at": "What is overdue"},
       {"t": "Which statutory tasks are due?", "at": "Which statutory tasks are due"},
       {"t": "How am I doing?", "at": "How am I doing"},
       {"t": "Which assets keep failing?", "at": "Which assets keep failing"}]},
     {"kind": "flow", "heading": "Where each question is answered", "start": "A mobile app is built", "nodes": [
       {"t": "The app", "b": "Doing work, one job at a time", "at": "one job at a time"},
       {"t": "Built-in dashboards", "b": "Evaluate first", "s": "blue", "at": "evaluate those first"},
       {"t": "Read-only Power BI", "b": "Alongside the app, never replacing it", "s": "green", "at": "a read-only Microsoft Power BI view"}]}]}},

 end_sec("EVO", 7),
]
