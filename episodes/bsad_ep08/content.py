# Building Safety and Asset Data, Episode 8: Worked Example, Handing Over a New Hospital Block into Maximo Application Suite 9.2.
# Source of truth: scaitechs.com article "Handing Over a New Hospital Block's Information into Maximo Application Suite 9.2" (illustrative scenario). Synthetic only.
from series_cafm_extra import ep_meta, title_sec, end_sec, synthetic_sec

EP = ep_meta("BSAD", 8, "Article 'Handing Over a New Hospital Block's Information into Maximo Application Suite 9.2' (scaitechs.com, Insights, illustrative scenario)")
EP["summary"] = "A synthetic worked example: an estates team sets asset information requirements early, scores each contractor data drop, verifies before opening and loads a new ward block into Maximo Application Suite 9.2."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-new-build-handover-mas92"
EP["tags"] = "#MaximoApplicationSuite #Maximo #AssetHandover #HealthcareEstates #BuildingSafety #WorkedExample"
EP["sections"] = [
 title_sec("BSAD", 8),
 synthetic_sec("synthetic scenario",
  "This worked example is a synthetic scenario, built for teaching. It does not describe any real organisation, building, person or engagement."),

 {"id": "02", "chapter": "The Situation", "narration":
  "A healthcare estates team runs Maximo Application Suite 9.2 for a large acute hospital site. A new nine-storey ward block, over 18 metres high, is being designed and built. "
  "Hospitals of that height are within the higher-risk building definition during design and construction, so the project follows those procedures for that phase. "
  "In occupation, the accountable person duties for residential buildings do not apply, so the team chooses to apply golden thread principles as good practice, and takes advice on its other duties, including fire safety law. "
  "The contractor holds the information in a common data environment, and the team wants it loaded in a usable form, not as thousands of PDFs.",
  "visual": {"kind": "cards", "heading": "The situation", "items": [
     {"t": "Nine-storey ward block", "b": "Over 18 metres · new build", "s": "navy", "at": "A new nine-storey ward block"},
     {"t": "In scope while built", "b": "Higher-risk procedures for design and construction", "s": "red", "at": "during design and construction"},
     {"t": "Good practice in use", "b": "Golden thread principles by choice", "s": "green", "at": "as good practice"}]}},

 {"id": "03", "chapter": "Requirements and Data Drops", "bar": "Requirements and drops", "narration":
  "Step one: set the information requirements early. Eighteen months before handover, the team publishes its asset information requirements: classes, mandatory fields, hierarchy and naming rules, documents to link per asset, and the delivery format. "
  "Step two: define the floors and spaces in Maximo Application Suite 9.2 in advance, with references the contractor must use. "
  "Step three: score every data drop during construction and return an exception list. In the synthetic results, mandatory field completeness rises from 62% at the first drop to 84%, then 98.6% before handover, and linked certificates from 18% to 96%.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Before construction ends", "end": "Step three", "nodes": [
       {"t": "Requirements", "b": "Published eighteen months ahead", "s": "blue", "at": "Eighteen months before handover"},
       {"t": "Locations defined", "b": "References the contractor must use", "at": "define the floors and spaces"}]},
     {"kind": "flow", "heading": "Scored data drops (synthetic)", "start": "Step three", "nodes": [
       {"t": "Drop 1", "b": "62% fields · 18% certificates", "s": "red", "at": "62% at the first drop"},
       {"t": "Drop 2", "b": "84% fields", "s": "amber", "at": "to 84%"},
       {"t": "Drop 3", "b": "98.6% fields · 96% certificates", "s": "green", "at": "98.6% before handover"}]}]}},

 {"id": "04", "chapter": "Verify, Load and Link", "bar": "Verify and load", "narration":
  "Step four: verify safety-critical assets on site before the wards open, while access is easy: fire dampers, fire doors, alarm devices, emergency lighting, medical gas zone valves and lifts. "
  "Step five: load locations, assets, classifications and specifications through standard object structures, with a dry run and reconciliation. "
  "Step six: build preventive maintenance records and job plans per class from the task standard, with its version and a criticality code. "
  "Step seven: attach each certificate to its asset. Step eight: switch on eAudit on key fields before any operational data exists.",
  "visual": {"kind": "check", "heading": "Steps 4 to 8", "items": [
     {"t": "Verify before opening", "at": "verify safety-critical assets on site"},
     {"t": "Load through object structures", "at": "through standard object structures"},
     {"t": "PPM and job plans from the standard", "at": "build preventive maintenance records"},
     {"t": "Certificates attached to assets", "at": "attach each certificate"},
     {"t": "eAudit from day one", "s": "blue", "at": "switch on eAudit"}]}},

 {"id": "05", "chapter": "Outcome and Lessons", "bar": "Outcome and lessons", "narration":
  "At handover, in this synthetic example, every asset has a valid location, 98.6% of mandatory fields are complete, every safety-critical asset is verified, and every statutory task is active on day one. "
  "Finding the commissioning certificate for a given damper takes about a minute. "
  "The lessons: put information requirements in the contract long before handover. Scoring each drop gives fast, objective feedback. Verifying before opening is far cheaper than in a working clinical building. "
  "Be precise about which legal duties apply, and record when you apply a principle as good practice. And turn audit on from day one.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "At handover (synthetic)", "cols": 2, "end": "The lessons", "items": [
       {"t": "100%", "b": "Valid locations", "s": "green", "at": "every asset has a valid location"},
       {"t": "98.6%", "b": "Mandatory fields complete", "s": "green", "at": "98.6% of mandatory fields"},
       {"t": "100%", "b": "Statutory tasks active on day one", "s": "green", "at": "every statutory task is active"},
       {"t": "About 1 minute", "b": "To find a commissioning certificate", "s": "blue", "at": "takes about a minute"}]},
     {"kind": "check", "heading": "Lessons", "start": "The lessons", "items": [
       {"t": "Requirements in the contract early", "at": "put information requirements in the contract"},
       {"t": "Score every drop", "at": "Scoring each drop"},
       {"t": "Verify before opening", "at": "Verifying before opening"},
       {"t": "Be precise about legal duties", "at": "Be precise about which legal duties apply"},
       {"t": "Audit from day one", "at": "turn audit on from day one"}]}]}},

 end_sec("BSAD", 8),
]
