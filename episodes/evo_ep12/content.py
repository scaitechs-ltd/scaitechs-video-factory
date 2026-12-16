# MRI Evolution Deep Dives, Episode 12: Case Study, Onboarding a 300-Site Asset Register Into MRI Evolution.
# Source of truth: scaitechs.com article "Illustrative Scenario: A Facilities Provider Onboards a New 300-Site Contract's Asset Register Into MRI Evolution From Spreadsheets". Synthetic only.
from series_cafm_extra import ep_meta, title_sec, end_sec, synthetic_sec

EP = ep_meta("EVO", 12, "Article 'Illustrative Scenario: A Facilities Provider Onboards a New 300-Site Contract's Asset Register Into MRI Evolution From Spreadsheets' (scaitechs.com, Insights)")
EP["summary"] = "A synthetic case study: a fictional FM provider loads, verifies and starts PPM for a 300-site retail estate in MRI Evolution within twelve weeks, from inherited spreadsheets."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-300-site-asset-register"
EP["tags"] = "#MRIEvolution #Mobilisation #AssetRegister #DataMigration #FacilitiesManagement #CaseStudy"
EP["sections"] = [
 title_sec("EVO", 12),
 synthetic_sec("synthetic scenario",
  "This case study is a synthetic scenario, built for teaching. DEMO FM Services and DEMO Retail Group are fictional, and all figures are illustrative."),

 {"id": "02", "chapter": "What Arrives", "narration":
  "DEMO FM Services has won a contract to maintain 300 sites for a fictional retailer: stores, two distribution centres and a head office. The contract starts in twelve weeks, and the provider runs MRI Evolution. "
  "What arrives: a site list with 312 rows, eleven asset spreadsheets with about 41,000 rows, inconsistent columns, free-text descriptions such as AC unit, A slash C, and split unit cassette 2, and PDF certificates for about 60% of sites. "
  "In weeks one and two, scope is agreed. By day one: live sites, maintainable assets and statutory and contractual PPM. Within 90 days: remaining assets and historical certificates. Not loaded: closed sites and the outgoing job history, kept as a read-only archive.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "What arrives (synthetic)", "cols": 2, "end": "In weeks one and two", "items": [
       {"t": "312 site rows", "b": "Duplicates and closed stores", "s": "amber", "at": "a site list with 312 rows"},
       {"t": "About 41,000 asset rows", "b": "Eleven spreadsheets", "s": "navy", "at": "eleven asset spreadsheets"},
       {"t": "Free-text descriptions", "b": "AC unit · A/C · split unit cassette", "s": "red", "at": "free-text descriptions"},
       {"t": "Certificates for about 60%", "b": "As PDFs", "at": "PDF certificates"}]},
     {"kind": "flow", "heading": "Scope", "start": "In weeks one and two", "nodes": [
       {"t": "Day one", "b": "Sites · maintainable assets · statutory PPM", "s": "blue", "at": "By day one"},
       {"t": "Within 90 days", "b": "Remaining assets · old certificates", "at": "Within 90 days"},
       {"t": "Not loaded", "b": "Closed sites · old job history archived", "s": "amber", "at": "Not loaded"}]}]}},

 {"id": "03", "chapter": "Profiling and Mapping", "bar": "Profiling and mapping", "narration":
  "Profiling finds 3,900 rows whose site names do not match the site list, 7,200 with blank or free-text asset types, 4,600 probable duplicates, and 1,150 rows for closed sites. "
  "The site list is cleaned first, because everything hangs off it, leaving exactly 300 sites with agreed names and validated addresses. "
  "Then the biggest task: about 2,700 distinct descriptions. The team maps the top 300, covering about 85% of rows, in workshops with engineering leads. Simple keyword rules handle the next tranche. And the long tail goes to site surveys, rather than guessing.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Profiling (synthetic)", "cols": 2, "end": "The site list is cleaned first", "items": [
       {"t": "3,900", "b": "Site names not matching", "s": "red", "at": "3,900 rows"},
       {"t": "7,200", "b": "Asset type blank or free text", "s": "red", "at": "7,200 with blank"},
       {"t": "4,600", "b": "Probable duplicates", "s": "amber", "at": "4,600 probable duplicates"},
       {"t": "1,150", "b": "Rows for closed sites", "s": "amber", "at": "1,150 rows for closed sites"}]},
     {"kind": "flow", "heading": "From 2,700 descriptions to controlled types", "start": "The site list is cleaned first", "nodes": [
       {"t": "Site list first", "b": "Exactly 300 sites", "s": "blue", "at": "The site list is cleaned first"},
       {"t": "Map the head", "b": "Top 300, about 85% of rows", "at": "maps the top 300"},
       {"t": "Keyword rules", "b": "The next tranche", "at": "Simple keyword rules"},
       {"t": "Survey the tail", "b": "Rather than guessing", "s": "green", "at": "the long tail goes to site surveys"}]}]}},

 {"id": "04", "chapter": "Survey and Rehearse", "bar": "Survey and rehearse", "narration":
  "Three hundred sites cannot be surveyed in four weeks, so survey effort follows priority. At every site, statutory and critical assets: fire, water, gas, electrical distribution, lifts and food refrigeration. "
  "A full survey at a sample of 30 sites, to estimate accuracy elsewhere. And verification on the first PPM visit everywhere else. "
  "The sample suggests about 12% of non-critical listed assets no longer exist, and about 8% of real assets are missing, which sets client expectations early. "
  "Two full rehearsal loads follow, each with a reconciliation: 300 sites loaded, about 31,000 assets and 48,200 schedules, with every rejected row investigated. The first rehearsal finds asset types missing in the target configuration.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Survey by priority", "end": "Two full rehearsal loads", "nodes": [
       {"t": "Every site", "b": "Statutory and critical assets", "s": "red", "at": "At every site"},
       {"t": "Sample of 30", "b": "Full survey to estimate accuracy", "s": "blue", "at": "a sample of 30 sites"},
       {"t": "First PPM visit", "b": "Verification everywhere else", "at": "verification on the first PPM visit"}],
      "band": {"t": "Honest expectations", "b": "About 12% no longer exist · about 8% missing", "s": "amber", "at": "about 12% of non-critical"}},
     {"kind": "cards", "heading": "Rehearsal loads (synthetic)", "start": "Two full rehearsal loads", "items": [
       {"t": "300 sites", "b": "Loaded, none rejected", "s": "green", "at": "300 sites loaded"},
       {"t": "About 31,000 assets", "b": "Every rejection investigated", "s": "blue", "at": "about 31,000 assets"},
       {"t": "48,200 schedules", "b": "Configuration gaps found early", "at": "48,200 schedules"}]}]}},

 {"id": "05", "chapter": "Outcome and Lessons", "bar": "Outcome and lessons", "narration":
  "After 90 days, in this synthetic example, all 300 sites have verified statutory assets, fully verified registers rise from 30 sites to 210, open register exceptions fall from 1,900 to 260, and 93% of statutory PPM is completed on time. These figures illustrate direction, not a benchmark. "
  "The lessons. Clean the site list first. Map the head of the distribution and survey the tail. Day-one compliance matters more than day-one completeness. "
  "Rehearse twice. Test PPM generation against the contract, because correct data can still produce the wrong workload. And share the estimated accuracy of inherited data with the client early.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "After 90 days (synthetic)", "cols": 2, "end": "The lessons", "items": [
       {"t": "300 of 300", "b": "Verified statutory assets", "s": "green", "at": "all 300 sites"},
       {"t": "30 to 210", "b": "Fully verified registers", "s": "blue", "at": "from 30 sites to 210"},
       {"t": "1,900 to 260", "b": "Open register exceptions", "s": "green", "at": "from 1,900 to 260"},
       {"t": "93%", "b": "Statutory PPM on time", "s": "green", "at": "93% of statutory PPM"}]},
     {"kind": "check", "heading": "Lessons", "start": "The lessons", "items": [
       {"t": "Clean the site list first", "at": "Clean the site list first"},
       {"t": "Map the head, survey the tail", "at": "Map the head"},
       {"t": "Compliance before completeness", "at": "Day-one compliance"},
       {"t": "Rehearse twice", "at": "Rehearse twice"},
       {"t": "Test PPM against the contract", "at": "Test PPM generation"},
       {"t": "Share accuracy estimates early", "at": "share the estimated accuracy"}]}]}},

 end_sec("EVO", 12),
]
