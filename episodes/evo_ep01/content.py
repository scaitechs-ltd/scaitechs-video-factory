# MRI Evolution Deep Dives, Episode 1: What Changes in MRI Evolution v7.
# Source of truth: scaitechs.com article "What Changes in MRI Evolution v7: A Practical Reading of the Public Announcements". Narration = captions.
# Only what MRI Software has published publicly; our own views are labelled as inference.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("EVO", 1, "Article 'What Changes in MRI Evolution v7: A Practical Reading of the Public Announcements' (scaitechs.com, Insights)")
EP["summary"] = "A practical reading of MRI Software's public announcement of MRI Evolution v7: the four areas of change, what users notice first, questions before enabling connected modules, and an upgrade checklist."
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-v7-whats-new"
EP["tags"] = "#MRIEvolution #CAFM #FacilitiesManagement #CAFMUpgrade #PowerBI"
EP["sections"] = [
 title_sec("EVO", 1),

 {"id": "01", "chapter": "What MRI Has Said", "bar": "The announcement", "narration":
  "Every major CAFM release raises the same questions. What is new? What will users notice on day one? What needs planning? "
  "This episode reads MRI Software's public material on MRI Evolution v7 and turns it into a planning checklist. We stick to what MRI has published, and label our own views as inference. "
  "MRI published a blog post on 31 March 2026 positioning the release around improved customisation, intuitive navigation and integrations to the wider ecosystem. The announcement groups the changes into four areas.",
  "visual": {"kind": "cards", "heading": "MRI Evolution v7: the public announcement", "items": [
     {"t": "Public sources only", "b": "Our own views labelled as inference", "s": "amber", "at": "label our own views as inference"},
     {"t": "31 March 2026", "b": "MRI Software blog post", "s": "navy", "at": "on 31 March 2026"},
     {"t": "Four areas of change", "b": "Grouped by the announcement", "s": "blue", "at": "into four areas"}]}},

 {"id": "02", "chapter": "Four Areas of Change", "bar": "Four areas", "narration":
  "First, look, feel and navigation: a modernised interface, a new navigation menu, onboarding tutorials, and in-app notifications for releases and what's new videos. "
  "Second, connected modules: Energy Management, Footfall Analytics and an IoT Hub, with starter packs arranged through an account manager. "
  "Third, insight and AI assistance: MRI Agora Insights dashboards, and MRI Agora Assistant, described as an intelligent helpdesk that answers queries and automates everyday tasks. "
  "Fourth, named modules: a Reach Dashboard, Time Sheets and Customer Satisfaction, named without much detail, so ask MRI for the current description for your edition. "
  "The post says little about architecture, hosting, mobile apps or upgrade steps. Those belong in a conversation with MRI and in your licensed release notes.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Four areas of change", "cols": 2, "end": "The post says little", "items": [
       {"t": "1. Look, feel and navigation", "b": "New menu · tutorials · in-app notifications", "at": "First, look, feel and navigation"},
       {"t": "2. Connected modules", "b": "Energy · footfall · IoT Hub", "at": "Second, connected modules"},
       {"t": "3. Insight and AI assistance", "b": "MRI Agora Insights · MRI Agora Assistant", "at": "Third, insight and AI assistance"},
       {"t": "4. Named modules", "b": "Reach Dashboard · Time Sheets · Customer Satisfaction", "at": "Fourth, named modules"}]},
     {"kind": "cards", "heading": "Not covered by the announcement", "start": "The post says little", "items": [
       {"t": "Architecture and hosting", "s": "amber", "at": "architecture, hosting"},
       {"t": "Mobile apps and upgrade steps", "s": "amber", "at": "mobile apps or upgrade steps"},
       {"t": "Ask MRI · read release notes", "s": "blue", "at": "your licensed release notes"}]}]}},

 {"id": "03", "chapter": "What Users Notice First", "bar": "What users notice", "narration":
  "In CAFM upgrades, the first thing users react to is navigation. A new menu changes muscle memory, and helpdesk operators and planners feel it most. "
  "Inference: because MRI highlights a new menu and tutorials, plan for a short period of slower working while users relearn routes. "
  "List the ten to fifteen tasks each user group performs most, and walk through each one in a test environment. Record short internal walkthroughs. "
  "Brief the helpdesk first, because they meet frustrated callers before anyone else. And check saved filters, grid layouts and personal dashboards.",
  "visual": {"kind": "check", "heading": "Preparing users", "items": [
     {"t": "Top tasks per user group, tested", "at": "List the ten to fifteen tasks"},
     {"t": "Short internal walkthroughs", "at": "Record short internal walkthroughs"},
     {"t": "Helpdesk briefed first", "s": "blue", "at": "Brief the helpdesk first"},
     {"t": "Filters, layouts and dashboards checked", "at": "check saved filters"}]}},

 {"id": "04", "chapter": "Before You Switch On Connected Modules", "bar": "Connected modules", "narration":
  "Energy, footfall and IoT data can drive real maintenance decisions: a plant room running hot, a busy washroom, a meter that jumps overnight. But each feed brings data questions. "
  "Which assets and locations will it attach to? If the register or hierarchy is patchy, fix that first. "
  "Who owns the thresholds that turn a reading into a job? What volume of jobs will it create? Pilot on a few sites and measure before scaling. "
  "What happens when the feed stops, and who is told? And for service providers, does sensor-driven work count against contractual response times?",
  "visual": {"kind": "cards", "heading": "Five questions before switching on", "cols": 3, "items": [
     {"t": "Attach to what?", "b": "The right asset or space", "s": "blue", "at": "Which assets and locations"},
     {"t": "Who owns thresholds?", "b": "When a reading becomes a job", "at": "Who owns the thresholds"},
     {"t": "How many jobs?", "b": "Pilot, measure, then scale", "s": "amber", "at": "What volume of jobs"},
     {"t": "Silent feeds?", "b": "Who notices, who is told", "at": "What happens when the feed stops"},
     {"t": "Contracts and SLAs?", "b": "Response times and reporting", "at": "contractual response times"}]}},

 {"id": "05", "chapter": "Dashboards and AI Assistance", "bar": "Dashboards and AI", "narration":
  "Dashboards and an AI assistant will attract senior attention. Both depend on the quality of the underlying data. "
  "Inference: an assistant can only be as reliable as the records it reads. Agree three expectations before rollout. "
  "Define the twenty questions managers really ask, such as overdue statutory PPM by site or first-time fix rate, and test against them. "
  "Agree one definition for each measure: on time can mean attended on time, completed on time, or both. "
  "And keep a reconciliation habit, comparing a dashboard figure with a simple count. "
  "Built-in dashboards and an external Microsoft Power BI model are not competitors: one serves daily users, the other combined reporting across systems.",
  "visual": {"kind": "cards", "heading": "Three expectations before rollout", "items": [
     {"t": "The questions that matter", "b": "Twenty real management questions", "at": "Define the twenty questions"},
     {"t": "One definition per measure", "b": "Attended, completed, or both", "s": "amber", "at": "Agree one definition"},
     {"t": "Reconcile regularly", "b": "Dashboard figure versus a count", "s": "green", "at": "keep a reconciliation habit"}],
     "note": "Built-in dashboards for daily users · Microsoft Power BI for cross-system reporting"}},

 {"id": "06", "chapter": "Upgrade Checklist", "bar": "Checklist", "narration":
  "Here is a generic checklist; your release notes and MRI's guidance take precedence. "
  "Before: read the release notes for your exact version and edition, inventory your configuration and integrations, confirm licensed modules, agree a test plan, and take baseline counts of open jobs, active assets and live PPM schedules. "
  "During: test in non-production with realistic volumes, run end-to-end scenarios from a reactive call to a report, generate a period of PPM and compare, and check integrations and exports. "
  "After: repeat the baseline counts, collect feedback in the first two weeks, and decide deliberately which connected modules to pilot.",
  "visual": {"kind": "flow", "heading": "Upgrade checklist", "nodes": [
     {"t": "Before", "b": "Release notes · configuration · licences · test plan · baseline counts", "at": "Before: read the release notes"},
     {"t": "During", "b": "Realistic volumes · end-to-end scenarios · PPM comparison · integrations", "s": "blue", "at": "During: test in non-production"},
     {"t": "After", "b": "Recount · feedback · deliberate pilots", "s": "green", "at": "After: repeat the baseline counts"}]}},

 {"id": "07", "chapter": "Mixed Estates and Summary", "bar": "Summary", "narration":
  "Many teams run more than one asset system, such as MRI Evolution for building services and IBM Maximo 7.6 or Maximo Application Suite 9.2 for heavy plant. "
  "A major release is a good moment to look again at how data moves between them: one owner per record, agreed definitions and a reconciliation routine. "
  "In short, the practical work sits in user readiness, data quality and careful piloting. Tidy the register, agree definitions, test the end-to-end job journey, and the new capabilities have something solid to build on.",
  "visual": {"kind": "cards", "heading": "In summary", "items": [
     {"t": "User readiness", "b": "Navigation, tasks, helpdesk first", "s": "blue", "at": "user readiness"},
     {"t": "Data quality", "b": "Register, definitions, reconciliation", "s": "blue", "at": "data quality"},
     {"t": "Careful piloting", "b": "Connected modules, one step at a time", "s": "green", "at": "careful piloting"}]}},

 end_sec("EVO", 1),
]
