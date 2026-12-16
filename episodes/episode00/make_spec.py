#!/usr/bin/env python3
"""Episode 0 (series introduction) v1.1: builds script.md (renderer table format) from source_script_v1.0.md,
timings_est.json, and spec.json. v1.1 (house style): spoken title card first (narration part 1), the v1.0 narration as part 2,
chapter labels for the chapter bar, and an end card pointing to Episode 1."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "video01_v3"))
from make_spec import box, arrow, text, row, fade, cam, spot  # shared helpers

src = []
for line in open(os.path.join(HERE, "source_script_v1.0.md"), encoding="utf-8"):
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if line.startswith("|") and len(c) == 4 and re.match(r"\d", c[0]): src.append((c[0], c[2], c[3]))
TITLE = "Maximo Application Suite 9 Integration: the series, in under four minutes."
ids = [f"{i + 1:02d}" for i in range(len(src))]
L = ["# Episode 0 script v1.1 (renderer table)", "", "Generated from source_script_v1.0.md plus the v1.1 title card. Narration = caption text; voice from ssml/.", "",
     "| # | Section | Start | Length | SSML part | Narration (as captions show it) | On screen |", "|---|---|---|---|---|---|---|",
     f"| 00 | 0 Title | | | 1 | {TITLE} | House title card: series, Episode 0 of 5, title, company. |"]
tim = {"_note": "Estimated at ~145 wpm plus breaks; replaced by measured timings once the narration exists."}
for i, (name, narr, vis) in zip(ids, src):
    L.append(f"| {i} | {name} | | | 2 | {narr} | {vis} |")
    tim[i] = round(len(narr.split()) / 145 * 60 + 0.9, 1)
tim["00"] = round(len(TITLE.split()) / 145 * 60 + 1.2, 1)
tim["01"] += 0.4  # leading silence in the SSML
tim["99"] = 18.0
open(os.path.join(HERE, "script.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
json.dump(tim, open(os.path.join(HERE, "timings_est.json"), "w"), indent=1)

S = []
# 00 hook
S.append({"id": "01", "scenes": [{"chrome": "plain", "world": [1760, 780], "elements": [
  box("w1", 110, 60, 760, 150, "Cutover weekend", "Manage is live on Maximo Application Suite 9 · smoke tests green", "green", ts=30, bs=22),
  box("w2", 110, 250, 760, 150, "Monday morning", "The finance system has received nothing since Friday", "red", op=0, ts=30, bs=22),
  text("lane", 960, 70, "Sequential queue to finance", 28),
  box("q1", 960, 130, 170, 120, "Msg 1", "Processed", "green"), box("q2", 1150, 130, 170, 120, "Msg 2", "Fails", "red", op=0),
  box("q2n", 1150, 130, 170, 120, "Msg 2", "Order", None), box("q3", 1340, 130, 170, 120, "Msg 3", "Waiting", "grey", op=0),
  box("q3n", 1340, 130, 170, 120, "Msg 3", "Order", None),
  {"id": "cnt", "type": "counter", "x": 960, "y": 300, "label": "Days of orders waiting: ", "size": 38, "color": "#D93F45", "opacity": 0},
  box("quiet", 110, 470, 1400, 170, "Nothing crashed. Nothing alerted.", "The integration simply went quiet", "dashed", op=0, ts=40, bs=28),
  text("note", 110, 700, "Synthetic example", 20, "Regular", "#7A879F")],
 "steps": [fade("On Monday morning", ["w2"]), fade("A sequential queue stopped", ["q2", "q3"]), fade("A sequential queue stopped", ["q2n", "q3n"], 0),
           fade("three days of orders", ["cnt"]), {"at": "three days of orders", "op": "counter", "id": "cnt", "from": 0, "to": 3, "dur": 3},
           fade("Nothing crashed", ["quiet"])]}]})
# 01 why integration
why = [("One planned project", "The application moves together", "The application moves"), ("Partner by partner", "Own release cycle, credentials, idea of success", "The integrations move"),
       ("Authentication changes", "", "Authentication changes"), ("Server addresses change", "", "Server addresses change"),
       ("Queues behave differently", "Inside the new platform", "Queues behave differently"), ("The builders moved on", "Integration is rarely anyone's whole job", "the people who built")]
S.append({"id": "02", "scenes": [{"chrome": "full", "title": "Why integration is where upgrades go wrong", "elements":
  [box(f"y{k}", 50 + 565 * (k % 3), 40 + 300 * (k // 3), 530, 250, t, b, "navy" if k < 2 else None, op=0.48, ts=30, bs=22) for k, (t, b, at) in enumerate(why)],
  "steps": [fade(at, [f"y{k}"]) for k, (t, b, at) in enumerate(why)]}]})
# 02-07 series map
eps = [("0", "Series Introduction", "You are here"), ("1", "MIF, REST API or MxLoader", "Synchronous or asynchronous first"),
       ("2", "Integration Patterns That Hold Up", "Queues, Kafka, reprocessing, idempotency"), ("3", "Secure Data Exchange", "Gateways, integration users, unshared keys"),
       ("4", "Lightweight Governance", "Interface catalogue, short change board"), ("5", "Maximo 7.6 to Maximo Application Suite 9", "What breaks, and how to assess it")]
tiles = [box(f"t{k}", 20 + 290 * k, 80, 270, 420, f"Episode {n}", f"{t}\n\n{s}", "navy" if k == 0 else "blue", op=1 if k == 0 else 0.48, ts=28, bs=21, pad=24, groups=["map"])
         for k, (n, t, s) in enumerate(eps)]
for sid, k, at in (("03", 0, "start"), ("04", 1, "start"), ("05", 2, "start"), ("06", 3, "start"), ("07", 4, "start"), ("08", 5, "start")):
    steps = [spot("start", "map", [f"t{k}"])] if k else [spot("start", "map", ["t0"])]
    if sid == "08": steps.append({"at": "how to assess every interface", "op": "undim", "group": "map"})
    S.append({"id": sid, "scenes": [{"chrome": "full", "title": "Maximo Application Suite 9 Integration: The Series", "elements": [dict(t) for t in tiles], "steps": steps}]})
# 08 outcome
good = [("A route and a reason for every interface", "a route and a reason"), ("A named owner", "a named owner"),
        ("Monitoring where it matters", "monitoring where it matters"), ("A regression test after every update", "a regression test")]
S.append({"id": "09", "scenes": [{"chrome": "full", "title": "What good looks like", "elements":
  [box(f"g{k}", 160, 40 + 150 * k, 1440, 120, "✓   " + t, "", "green", op=0.48, ts=32, align="left", pad=40) for k, (t, at) in enumerate(good)],
  "steps": [fade(at, [f"g{k}"]) for k, (t, at) in enumerate(good)]}]})
# 09 who for
who = [("Maximo architects", "Design the interfaces", "Maximo architects"), ("Integration developers", "Build and test them", "integration developers"),
       ("Programme managers", "Put a date on the plan and keep it", "programme managers")]
S.append({"id": "10", "scenes": [{"chrome": "full", "title": "Who the series is for", "elements":
  [box(f"p{k}", 50 + 565 * k, 110, 530, 380, t, b, "navy", op=0.48, ts=34, bs=26) for k, (t, b, at) in enumerate(who)] +
  [text("nv", 50, 560, "No vendor pitch: the decisions and checks that keep data moving", 30, "SemiBold", op=0.48)],
  "steps": [fade(at, [f"p{k}"]) for k, (t, b, at) in enumerate(who)] + [fade("No vendor pitch", ["nv"])]}]})
# 10 how to use
S.append({"id": "11", "scenes": [{"chrome": "full", "title": "How to use the series", "elements": [
  {"id": "win", "type": "window", "x": 60, "y": 30, "w": 1000, "h": 620, "title": "www.scaitechs.com/insights (mock-up)"},
  text("h", 110, 110, "Article: the full guide", 34, "Bold"), box("d1", 110, 180, 900, 130, "Diagrams", "Every diagram from the episode", "blue"),
  box("d2", 110, 330, 900, 130, "Test scenarios", "Ready to adapt to your interfaces", "blue", op=0.48),
  box("d3", 110, 480, 900, 130, "Free tools", "Such as the route estimator", "blue", op=0.48),
  box("wv", 1120, 60, 600, 260, "Watch", "The episode, for the reasoning", "navy", op=0.48, ts=34, bs=26),
  box("ck", 1120, 360, 600, 260, "Keep the article open", "As your checklist for your own interface list", "green", op=0.48, ts=30, bs=24)],
 "steps": [fade("the test scenarios", ["d2"]), fade("free tools", ["d3"]), fade("Watch the episode", ["wv"]), fade("keep the article open", ["ck"])]}]})
# 11 CTA end card + 99 hold
end = {"chrome": "dark", "layout": "endscreen", "title": "Start with Episode 1", "subtitle": "Subscribe, and find every episode in the playlist and at www.scaitechs.com",
       "kicker": "Episode 1: MIF, REST API or MxLoader in Maximo Application Suite 9"}
S.append({"id": "12", "scenes": [dict(end)]})
S.append({"id": "99", "narration": "", "hold": 18.0, "scenes": [dict(end)]})
S.insert(0, {"id": "00", "scenes": [{"chrome": "dark", "kicker": "Maximo Application Suite 9 Integration · Episode 0 of 5",
  "title": "Maximo Application Suite 9 Integration: The Series in Under 4 Minutes",
  "subtitle": "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"}]})
BAR = {"01": "Hook", "02": "Why integration", "03": "The series", "04": "The series", "05": "The series", "06": "The series", "07": "The series",
       "08": "The series", "09": "What good looks like", "10": "Who it is for", "11": "How to use the series"}
for sec in S: sec["chapter"] = BAR.get(sec["id"])
json.dump({"series_label": "Maximo Application Suite 9 · Integration", "script": "script.md", "sections": S},
          open(os.path.join(HERE, "spec.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("episode00: script.md, timings_est.json, spec.json written;", len(S), "sections")
