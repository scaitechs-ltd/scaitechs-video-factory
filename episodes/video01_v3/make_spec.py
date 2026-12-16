#!/usr/bin/env python3
"""Generates spec.json for Video 01 v3.2 (MIF, REST API or MxLoader in Maximo Application Suite 9).
All on-screen wording follows the v3.2 script (= v3.1 wording + SKY-techs) after the Gate 0 fact check. Synthetic examples only."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

def box(i, x, y, w, h, title="", body="", style=None, op=None, ts=None, bs=None, groups=None, **k):
    e = {"id": i, "type": "box", "x": x, "y": y, "w": w, "h": h, "title": title, "body": body}
    if style: e["style"] = style
    if op is not None: e["opacity"] = op
    if ts: e["title_size"] = ts
    if bs: e["body_size"] = bs
    if groups: e["groups"] = groups
    e.update(k); return e
def arrow(i, x1, y1, x2, y2, op=None, **k):
    e = {"id": i, "type": "arrow", "x1": x1, "y1": y1, "x2": x2, "y2": y2}
    if op is not None: e["opacity"] = op
    e.update(k); return e
def text(i, x, y, t, size=24, weight="SemiBold", color="#0B2361", op=None, **k):
    e = {"id": i, "type": "text", "x": x, "y": y, "text": t, "size": size, "weight": weight, "color": color}
    if op is not None: e["opacity"] = op
    e.update(k); return e
def row(i, x, y, w, h, cols, widths, header=False, op=None, size=None):
    e = {"id": i, "type": "row", "x": x, "y": y, "w": w, "h": h, "cols": cols, "widths": widths, "header": header}
    if op is not None: e["opacity"] = op
    if size: e["size"] = size
    return e
def fade(at, ids, to=1, dur=0.5): return {"at": at, "op": "fade", "ids": ids, "to": to, "dur": dur}
def cam(at, fit, maxz=1.5, dur=1.4, **k):
    d = {"at": at, "op": "camera", "fit": fit, "maxz": maxz, "dur": dur}; d.update(k); return d
def spot(at, group, ids, frame=True, dur=0.5):
    return {"at": at, "op": "spotlight", "group": group, "ids": ids, "frame": frame, "dur": dur}

S = []  # sections

# ---------------- T0 opening title card (no narration): title, company, series and contents, as in the first version
CONTENTS = ['Three routes, side by side for years', 'Three front doors, one object structure', 'Synchronous: the caller waits', 'Asynchronous: accepted now, processed later', 'Sequential and continuous queues', 'Outbound: publish and invocation channels', 'Pros and cons', 'Where MxLoader fits', 'Risks and pitfalls', 'The decision guide', 'Most landscapes are hybrid', 'Extending from MIF to the REST API, step by step', 'Tests that prove each route', 'A free estimator, and what good looks like']
S.append({"id": "T0", "narration": "", "hold": 7.0, "scenes": [
 {"chrome": "dark", "layout": "opening", "kicker": "Maximo Application Suite 9 Integration · Episode 1 of 5",
  "title": "MIF, REST API or MxLoader in Maximo Application Suite 9",
  "subtitle": "Synchronous versus asynchronous, pros and cons, risks, a decision guide and the tests that prove it",
  "note": "The full guide · about 13 minutes", "items": CONTENTS}]})

# ---------------- 00 Hook (cold open, then contents card)
S.append({"id": "00", "scenes": [
 {"chrome": "plain", "start": "start", "end": "Elsewhere", "world": [1760, 780], "elements": [
   text("lane", 110, 90, "Sequential queue: one message at a time, in order", 34),
   box("m1", 110, 170, 300, 190, "Message 1", "Processed", "green", ts=28, bs=21),
   arrow("a1", 416, 265, 494, 265),
   box("m2", 500, 170, 300, 190, "Message 2", "Purchase order revision", ts=28, bs=21),
   box("m2e", 500, 170, 300, 190, "Message 2", "Fails validation: queue stops", "red", op=0, ts=28, bs=21),
   arrow("a2", 806, 265, 884, 265),
   box("m3", 890, 170, 300, 190, "Message 3", "Order", ts=28, bs=21),
   box("m3w", 890, 170, 300, 190, "Message 3", "Waiting", "grey", op=0, ts=28, bs=21),
   arrow("a3", 1196, 265, 1274, 265),
   box("m4", 1280, 170, 300, 190, "Message 4", "Order", ts=28, bs=21),
   box("m4w", 1280, 170, 300, 190, "Message 4", "Waiting", "grey", op=0, ts=28, bs=21),
   {"id": "cnt", "type": "counter", "x": 110, "y": 440, "label": "Orders waiting behind message 2: ", "size": 40, "color": "#D93F45", "opacity": 0},
   {"id": "cnt2", "type": "counter", "x": 110, "y": 515, "label": "Minutes since the queue stopped: ", "size": 32, "color": "#C77A00", "opacity": 0},
   box("alert", 1000, 420, 580, 200, "Alerts sent: none", "Nobody is watching queue depth or the age of the oldest message", "dashed", op=0, ts=28, bs=22),
   text("note", 110, 690, "Synthetic example", 20, "Regular", "#7A879F")],
  "steps": [fade("A purchase order revision", ["m2e"]),
            fade("every order behind it waits", ["m3w", "m4w", "cnt", "cnt2"]),
            {"at": "every order behind it waits", "op": "counter", "id": "cnt", "from": 0, "to": 37, "dur": 7},
            {"at": "every order behind it waits", "op": "counter", "id": "cnt2", "from": 0, "to": 48, "dur": 7},
            fade("Nobody is alerted", ["alert"])]},
 {"chrome": "plain", "start": "Elsewhere", "end": "This guide shows", "world": [1760, 780], "elements": [
   {"id": "win", "type": "window", "x": 110, "y": 50, "w": 1540, "h": 660, "title": "Customer portal (mock-up)"},
   text("h", 170, 140, "New service request", 32, "Bold"),
   {"id": "spin", "type": "spinner", "x": 196, "y": 262, "r": 22},
   text("sending", 240, 244, "Sending request to Maximo…", 26, "Medium", "#3A4A68"),
   box("to", 170, 210, 600, 120, "Request timed out", "The portal never saw the success response", "red", op=0),
   box("rt", 810, 210, 600, 120, "Retrying", "The same request is sent again", "amber", op=0),
   row("th", 170, 380, 1420, 64, ["Service request", "Description", "Location", "Created"], [300, 560, 330, 230], header=True),
   row("r1", 170, 452, 1420, 70, ["SR-10431", "Leaking valve in plant room", "Building B, level 1", "09:14:02"], [300, 560, 330, 230], op=0),
   row("r2", 170, 530, 1420, 70, ["SR-10432", "Leaking valve in plant room", "Building B, level 1", "09:14:33"], [300, 560, 330, 230], op=0),
   text("dup", 170, 630, "Two identical records (synthetic example)", 24, "SemiBold", "#C77A00", op=0)],
  "steps": [fade("Elsewhere", ["r1"], dur=0.6), fade("times out", ["spin", "sending"], 0, 0.3), fade("times out", ["to"]),
            fade("It retries", ["rt"]), fade("two identical service requests", ["r2", "dup"]),
            {"at": "two identical service requests", "op": "spotlight", "ids": ["r1", "r2"]}]},
 {"chrome": "dark", "layout": "contents", "start": "This guide shows", "end": "end",
  "title": "In this guide", "items": CONTENTS}]})

# ---------------- 01 Three routes (v3.1 facts)
G = ["tl", "tl2"]
S.append({"id": "01", "scenes": [{"chrome": "full", "title": "Three routes, side by side for years", "world": [1870, 730], "elements": [
  box("n6", 45, 120, 255, 290, "Maximo 6", "Maximo Enterprise Adapter: integration objects and interfaces", groups=G),
  arrow("e1", 304, 265, 341, 265, groups=G),
  box("n71", 345, 120, 255, 290, "Maximo 7.1", "Integration framework: object structures, channels, JMS queues", groups=G),
  arrow("e2", 604, 265, 641, 265, groups=G),
  box("n75", 645, 120, 255, 290, "Maximo 7.5", "OSLC integration, later used by the work centres and mobile apps", groups=G),
  arrow("e3", 904, 265, 941, 265, groups=G),
  box("n7602", 945, 120, 255, 290, "Maximo 7.6.0.2", "JSON API, later with API keys, bulk requests and file import", groups=G),
  arrow("e4", 1204, 265, 1241, 265, groups=G),
  box("n761", 1245, 120, 255, 290, "Maximo 7.6.1", "Kafka joins JMS as a message provider", groups=G),
  arrow("e5", 1504, 265, 1541, 265, groups=G),
  box("nmas", 1545, 120, 280, 290, "Maximo Application\nSuite 9", "JMS provider inside the cluster. API keys replace MAXAUTH", "navy", groups=G),
  text("restnote", 345, 425, "REST API (/maxrest) followed in later releases", 21, "Medium", "#3A4A68", op=0),
  box("band", 45, 480, 1780, 150, "MxLoader", "The free Excel tool by Bruno Portaluri: the everyday loading tool of many Maximo teams", "dashed", op=0, groups=["tl2"])],
 "steps": [cam("start", ["n6", "n71", "n75", "n7602", "n761", "nmas"], 1.2, 0.01, padx=70, clamp=False),
           cam("The integration framework", ["n6", "n71", "n75", "n7602"]),
           spot("The integration framework", "tl", ["n71"]),
           spot("replacing the Maximo Enterprise Adapter", "tl", ["n6"]),
           spot("A first REST API", "tl", ["n71"]), fade("A first REST API", ["restnote"]),
           spot("Maximo 7.5 added", "tl", ["n75"]),
           cam("From Maximo 7.6.0.2", ["n71", "n75", "n7602", "n761"]),
           spot("From Maximo 7.6.0.2", "tl", ["n7602"]),
           cam("Kafka joined JMS", ["n75", "n7602", "n761", "nmas"]),
           spot("Kafka joined JMS", "tl", ["n761"]),
           cam("Alongside them, MxLoader", ["n6", "nmas", "band"], 1.2, 1.8, padx=70, clamp=False),
           spot("Alongside them, MxLoader", "tl2", ["band"]),
           spot("What Maximo Application Suite changes", "tl2", ["nmas"])]}]})

# ---------------- 02 Three front doors
g = ["g"]
S.append({"id": "02", "scenes": [
 {"chrome": "full", "title": "Three front doors, one object structure", "end": "Three design rules follow", "elements": [
   box("d1", 40, 70, 330, 130, "MIF channels", "Enterprise services, publish channels", "blue", groups=g),
   box("d2", 40, 285, 330, 130, "REST API", "JSON over HTTPS", "blue", groups=g),
   box("d3", 40, 500, 330, 130, "MxLoader", "Excel workbook", "blue", groups=g),
   arrow("x1", 376, 135, 554, 300, groups=g), arrow("x2", 376, 350, 554, 350, groups=g), arrow("x3", 376, 565, 554, 400, groups=g),
   box("os", 560, 200, 400, 300, "Object structure", "Main object, children, fields and security options", "navy", ts=30, bs=22, groups=g),
   arrow("y1", 966, 300, 1104, 135, groups=g), arrow("y2", 966, 350, 1104, 350, groups=g), arrow("y3", 966, 400, 1104, 565, groups=g),
   box("r1", 1110, 70, 610, 130, "Business rules and automation scripts", "Run whichever door the data uses", groups=g),
   box("r2", 1110, 285, 610, 130, "Security", "Integration user, security group, API key", groups=g),
   box("r3", 1110, 500, 610, 130, "Manage database", "One commit per message, request or bulk item", groups=g)],
  "steps": [spot("all three routes end in the same place", "g", ["os"]),
            cam("MIF channels, the REST API and MxLoader", ["d1", "d2", "d3", "os"], 1.3),
            spot("MIF channels, the REST API and MxLoader", "g", ["d1", "d2", "d3"]),
            cam("so the same business rules", ["os", "r1", "r2", "r3"], 1.3),
            spot("so the same business rules", "g", ["r1"]),
            cam("whichever door the data uses", "full", dur=1.6),
            {"at": "whichever door the data uses", "op": "undim", "group": "g"}]},
 {"chrome": "full", "title": "Three design rules", "start": "Three design rules follow", "elements": [
   box("b1", 50, 90, 530, 440, "1  One object structure per interface", "Copied from the shipped MXAPI structures, never edited in place", ts=30, bs=24, pad=34, op=0),
   box("b2", 615, 90, 530, 440, "2  One integration user per partner", "Its own security group, so each API key carries only the rights that partner needs", ts=30, bs=24, pad=34, op=0),
   box("b3", 1180, 90, 530, 440, "3  Validation in the object structure", "Or in an automation script, not in the route, so changing route never changes behaviour", ts=30, bs=24, pad=34, op=0)],
  "steps": [fade("Build one object structure", ["b1"]), fade("Give every partner", ["b1"], 0.48), fade("Give every partner", ["b2"]),
            fade("And keep validation", ["b2"], 0.48), fade("And keep validation", ["b3"]),
            fade("so changing route never changes behaviour", ["b1", "b2"], 1)]}]})

# ---------------- 03 Synchronous
xs = [40, 380, 720, 1060, 1400]; cxs = [x + 150 for x in xs]
S.append({"id": "03", "scenes": [
 {"chrome": "full", "title": "Synchronous: the caller waits", "end": "One connection, one answer", "elements": [
   box("l1", xs[0], 30, 300, 100, "Caller", "Portal or partner"), box("l2", xs[1], 30, 300, 100, "Gateway", "TLS, quotas"),
   box("l3", xs[2], 30, 300, 100, "Manage REST API", ""), box("l4", xs[3], 30, 300, 100, "Object structure", "and rules"),
   box("l5", xs[4], 30, 300, 100, "Manage database", ""),
   box("wait", 40, 545, 300, 100, "The caller waits", "One open connection", "amber"),
   arrow("m1", cxs[0], 200, cxs[1], 200, op=0), text("t1", cxs[0] + 10, 158, "POST JSON + API key from a vault", 20, op=0),
   arrow("m2", cxs[1], 270, cxs[2], 270, op=0), text("t2", cxs[1] + 10, 228, "TLS, quotas, correlation ID", 20, op=0),
   arrow("m3", cxs[2], 340, cxs[3], 340, op=0), text("t3", cxs[2] + 10, 298, "Key resolved to a user, validated", 20, op=0),
   arrow("m4", cxs[3], 410, cxs[4], 410, op=0), text("t4", cxs[3] + 10, 368, "Save: commit or roll back", 20, op=0),
   arrow("m5", cxs[4], 490, cxs[0] + 10, 490, op=0, dashed=True),
   text("t5", 560, 505, "Success code with the new record's location, or an error code with a JSON body", 20, op=0)],
  "steps": [cam("start", ["l1", "l2", "l3", "l4", "l5", "wait"], 1.0, 0.01),
            cam("A typical call posts JSON", ["l1", "l2", "l3", "wait"], 1.3),
            fade("A typical call posts JSON", ["m1", "t1"]), fade("The gateway applies", ["m2", "t2"]),
            cam("Manage resolves the key", ["l3", "l4", "l5"], 1.3),
            fade("Manage resolves the key", ["m3", "t3"]), fade("commits or rolls back", ["m4", "t4"]),
            cam("The caller receives", "full", dur=1.6), fade("The caller receives", ["m5", "t5"])]},
 {"chrome": "full", "title": "Synchronous: the caller waits", "start": "One connection, one answer", "elements": [
   {"id": "win", "type": "window", "x": 230, "y": 30, "w": 1300, "h": 620, "title": "API client (generic mock-up)"},
   text("req", 290, 120, "POST  /maximo/api/os/mxapiasset", 30, "Bold"),
   text("hdr", 290, 175, "Header: apikey (from the vault)", 24, "Regular", "#3A4A68"),
   text("body", 290, 230, '{ "assetnum": "PUMP-0001", "siteid": "SITE1", "description": "Cooling water pump" }', 24, "Regular", "#3A4A68"),
   box("ok", 290, 320, 1180, 150, "Success response", "Location of the new record returned at once: the caller knows it was saved", "green", op=0, ts=30, bs=24),
   box("own", 290, 495, 1180, 110, "The caller owns every retry", "", "amber", op=0, ts=28),
   text("syn", 1290, 610, "Synthetic example", 18, "Regular", "#7A879F")],
  "steps": [fade("One connection, one answer", ["ok"], dur=0.6), fade("the caller owns every retry", ["own"])]}]})

# ---------------- 04 Asynchronous
ax = [30, 380, 730, 1080, 1430]
S.append({"id": "04", "scenes": [
 {"chrome": "full", "title": "Asynchronous: accepted now, processed later", "end": "The REST API is synchronous by default", "elements": [
   box("s", ax[0], 60, 290, 140, "Sender", "Partner system", groups=["f"]),
   box("es", ax[1], 60, 290, 140, "Enterprise service", "Accepts and stores", groups=["f"]),
   box("q", ax[2], 60, 290, 140, "Inbound queue", "or a Kafka topic", "blue", groups=["f"]),
   box("c", ax[3], 60, 290, 140, "Consumer", "Processes later", groups=["f"]),
   box("os", ax[4], 60, 290, 140, "Object structure", "Same rules as REST", groups=["f"]),
   arrow("f1", 324, 130, 376, 130), arrow("f2", 674, 130, 726, 130), arrow("f3", 1024, 130, 1076, 130, dashed=True), arrow("f4", 1374, 130, 1426, 130),
   text("tp", 1012, 215, "time passes", 20, "Medium", "#7A879F"),
   arrow("ack", 520, 250, 180, 250, op=0, dashed=True), text("ackt", 120, 268, "Acknowledgement, not a result", 21, op=0),
   arrow("e1", 875, 206, 875, 374, op=0, color="#D93F45"),
   box("err", 730, 380, 290, 140, "Error queue", "Failed message waits", "red", op=0),
   arrow("e2", 1024, 450, 1076, 450, op=0),
   box("rep", 1080, 380, 400, 140, "Message Reprocessing", "An administrator fixes the data and reprocesses, without a resend", "amber", op=0)],
  "steps": [cam("start", ["s", "es", "q", "c", "os"], 1.0, 0.01),
            spot("enterprise services writing to inbound queues", "f", ["es", "q"]),
            spot("REST file imports sent with the async option", "f", ["c"]),
            {"at": "The sender gets an acknowledgement", "op": "undim", "group": "f"},
            fade("The sender gets an acknowledgement", ["ack", "ackt"]),
            cam("Errors surface inside Maximo", ["q", "c", "err", "rep"], 1.3),
            fade("Errors surface inside Maximo", ["e1", "err"]), fade("reprocesses the message", ["e2", "rep"]),
            cam("The labels are not absolute", "full", dur=1.6)]},
 {"chrome": "full", "title": "The labels are not absolute", "start": "The REST API is synchronous by default", "elements": [
   {"id": "win", "type": "window", "x": 40, "y": 30, "w": 1040, "h": 620, "title": "REST file import (generic mock-up)"},
   text("req", 90, 115, "POST  /maximo/api/os/mxapiasset?async=1", 26, "Bold"),
   text("hdr", 90, 165, "Body: file with 1,000 records (synthetic)", 22, "Regular", "#3A4A68"),
   box("st", 90, 225, 940, 190, "Status URL", "Totals: 1,000 received · 997 processed · 3 errors · error file link", "blue", op=0, ts=28, bs=24),
   box("cron", 90, 440, 940, 150, "Processed later by a cron task", "On its schedule: an asynchronous load through the REST API", op=0, ts=26, bs=22),
   box("mif", 1130, 60, 590, 260, "MIF can be synchronous too", "Object structure services and invocation channels answer at once", "navy", op=0, ts=28, bs=23),
   box("model", 1130, 360, 590, 230, "What matters", "The processing model, not the product name", "green", op=0, ts=30, bs=24)],
  "steps": [fade("its asynchronous file import", ["st"]), fade("+2.5s", ["cron"]),
            fade("And MIF object structure services", ["mif"]), fade("What matters is the processing model", ["model"])]}]})

# ---------------- 05 Queues
L1 = ["lab1", "q1", "qa1", "q2", "qa2", "q3", "qa3", "q4", "adm"]
L2 = ["lab2", "c1", "ca1", "c2", "ca2", "c3", "ca3", "c4"]
els = [text("lab1", 40, 15, "Sequential queue: order kept, the flow stops at the first error", 26)]
for k in range(4):
    x = 40 + 300 * k
    els.append(box(f"q{k+1}", x, 65, 250, 120, f"Message {k+1}", ["Processed", "Order revision", "Order", "Order"][k], "green" if k == 0 else None, groups=["L"]))
    if k < 3: els.append(arrow(f"qa{k+1}", x + 254, 125, x + 296, 125, groups=["L"]))
els += [box("q2e", 340, 65, 250, 120, "Message 2", "Fails: queue stops", "red", op=0),
        box("q3w", 640, 65, 250, 120, "Message 3", "Waiting", "grey", op=0),
        box("q4w", 940, 65, 250, 120, "Message 4", "Waiting", "grey", op=0),
        box("adm", 1250, 65, 470, 120, "Administrator", "Fixes or deletes the message, then the queue resumes", "amber", op=0),
        text("lab2", 40, 245, "Continuous queue: the flow keeps moving, order not guaranteed", 26, groups=["L"])]
for k in range(4):
    x = 40 + 300 * k
    els.append(box(f"c{k+1}", x, 295, 250, 120, f"Message {k+1}", "Processed" if k != 1 else "Meter reading", "green" if k != 1 else None, groups=["L"]))
    if k < 3: els.append(arrow(f"ca{k+1}", x + 254, 355, x + 296, 355, groups=["L"]))
els += [box("c2e", 340, 295, 250, 120, "Message 2", "Fails", "red", op=0),
        arrow("down", 465, 421, 465, 489, op=0, color="#D93F45"),
        box("err", 300, 495, 560, 110, "Error queue", "The failed message waits for reprocessing", "red", op=0),
        box("mon", 1000, 470, 720, 160, "Monitoring (mock-up)", "Queue depth: 12  ·  Age of oldest message: 48 min  ·  Errors: 1", "navy", op=0, ts=26, bs=22)]
for i in els:
    if i["id"] == "lab1": i["groups"] = ["L"]
S.append({"id": "05", "scenes": [{"chrome": "full", "title": "Sequential and continuous queues", "elements": els,
 "steps": [spot("Sequential queues process", "L", ["lab1", "q1", "qa1", "q2", "qa2", "q3", "qa3", "q4"], frame=False),
           fade("stop at the first error", ["q2e", "q3w", "q4w"]), fade("until someone fixes", ["adm"]),
           fade("Continuous queues process", ["q2e", "q3w", "q4w", "adm"], 0.48),
           spot("Continuous queues process", "L", ["lab2", "c1", "ca1", "c2", "ca2", "c3", "ca3", "c4"], frame=False),
           fade("move failures to an error queue", ["c2e", "down", "err"]),
           {"at": "Outbound queues are sequential by default", "op": "undim", "group": "L"},
           fade("Outbound queues are sequential by default", ["q2e", "q3w", "q4w", "adm"], 1),
           fade("Monitor queue depth", ["mon"])]}]})

# ---------------- 06 Outbound
P = ["p1", "pa1", "p2", "pa2", "p3", "pf"]; I = ["i1", "ia1", "i2", "ia2", "i3", "if"]
S.append({"id": "06", "scenes": [{"chrome": "full", "title": "Outbound: publish and invocation channels", "elements": [
   text("ph", 60, 10, "Publish channel", 30, "Bold", groups=["o"]),
   box("p1", 60, 70, 760, 105, "Event in Manage", "For example a status change", groups=["o"]),
   arrow("pa1", 440, 181, 440, 219, groups=["o"]),
   box("p2", 60, 225, 760, 105, "Outbound queue", "The message is sent later; Manage retries on failure", "blue", groups=["o"]),
   arrow("pa2", 440, 336, 440, 374, groups=["o"]),
   box("p3", 60, 380, 760, 105, "External system", "Receives the message when it is ready", groups=["o"]),
   box("pf", 60, 520, 760, 110, "User transaction finishes without waiting", "", "green", groups=["o"]),
   text("ih", 940, 10, "Invocation channel", 30, "Bold", groups=["o"]),
   box("i1", 940, 70, 760, 105, "User action", "For example a budget check", groups=["o"]),
   arrow("ia1", 1320, 181, 1320, 219, groups=["o"]),
   box("i2", 940, 225, 760, 105, "Invocation channel", "Calls the external system now", groups=["o"]),
   arrow("ia2", 1320, 336, 1320, 374, groups=["o"]),
   box("i3", 940, 380, 760, 105, "External system answers", "Give it a short time-out", groups=["o"]),
   box("if", 940, 520, 760, 110, "The user waits; a slow partner slows Maximo", "", "red", groups=["o"])],
 "steps": [spot("A publish channel catches", "o", ["ph"] + P, frame=False),
           spot("An invocation channel calls", "o", ["ih"] + I, frame=False),
           spot("Most outbound traffic belongs", "o", ["ph"] + P, frame=False),
           {"at": "Keep invocation channels for the few", "op": "undim", "group": "o"}]}]})

# ---------------- 07 Pros and cons (balanced full-width layouts)
S.append({"id": "07", "scenes": [
 {"chrome": "full", "title": "Pros and cons of each route", "end": "By route", "elements": [
   row("hd", 90, 90, 1580, 84, ["", "Synchronous", "Asynchronous"], [400, 590, 590], header=True),
   row("r1", 90, 190, 1580, 92, ["Coupling", "Tight: both sides must be up", "Loose: the queue absorbs outages"], [400, 590, 590], op=0, size=26),
   row("r2", 90, 294, 1580, 92, ["Latency", "Milliseconds", "Seconds to minutes"], [400, 590, 590], op=0, size=26),
   row("r3", 90, 398, 1580, 92, ["Partner outage", "Becomes your outage", "Messages wait in the queue"], [400, 590, 590], op=0, size=26),
   row("r4", 90, 502, 1580, 92, ["Main risk", "Retries and duplicates", "A silent backlog"], [400, 590, 590], op=0, size=26)],
  "steps": [fade("Synchronous couples", ["r1"]), fade("latency is milliseconds", ["r2"]),
            fade("a partner's outage", ["r3"]), fade("the risk is a silent backlog", ["r4"])]},
 {"chrome": "full", "title": "Pros and cons of each route", "start": "By route", "elements": [
   {"id": "c1", "type": "card", "x": 50, "y": 40, "w": 530, "h": 620, "kicker": "Synchronous", "heading": "REST API", "top": "#13A3E6",
    "pros": ["Simple, immediate feedback", "Easy to test with Postman", "No queue set-up"], "cons": ["The caller must handle retries", "Duplicates when calls are retried"], "groups": ["cards"]},
   {"id": "c2", "type": "card", "x": 615, "y": 40, "w": 530, "h": 620, "kicker": "Asynchronous", "heading": "MIF", "top": "#0E9F8E",
    "pros": ["Survives outages", "Keeps order where needed", "Administrators can reprocess"], "cons": ["More configuration", "Errors invisible to the sender"], "groups": ["cards"]},
   {"id": "c3", "type": "card", "x": 1180, "y": 40, "w": 530, "h": 620, "kicker": "Excel tool", "heading": "MxLoader", "top": "#6B5BD6",
    "pros": ["Fast to prepare", "Business users understand Excel"], "cons": ["A desktop tool", "Not an unattended interface"], "groups": ["cards"]},
   box("mock", 80, 545, 470, 95, "POST /maximo/api/os/mxapisr", "API client mock-up: success response", "navy", op=0, ts=22, bs=18)],
  "steps": [spot("By route", "cards", ["c1"], dur=0.6), fade("easy to test with Postman", ["mock"]),
            fade("Asynchronous MIF survives", ["mock"], 0, 0.3), spot("Asynchronous MIF survives", "cards", ["c2"]),
            spot("MxLoader is fast to prepare", "cards", ["c3"]), {"at": "Use the cons as a checklist", "op": "undim", "group": "cards"}]}]})

# ---------------- 08 MxLoader
rows8 = [("WH-0101", "Main warehouse, bay 1", "SITE1"), ("WH-0102", "Main warehouse, bay 2", "SITE1"),
         ("PLANT-B1", "Plant room, building B", "SITE1"), ("YARD-07", "Outdoor yard 7", "SITE9"), ("ROOF-A", "Roof, building A", "SITE1")]
els = [{"id": "win", "type": "window", "x": 40, "y": 30, "w": 1010, "h": 610, "title": "Excel workbook (generic mock-up)"},
       row("hd", 70, 105, 950, 58, ["Location", "Description", "Site", "Result"], [210, 390, 150, 200], header=True, size=22)]
for k, (a, b, c) in enumerate(rows8):
    y = 172 + 70 * k
    els.append(row(f"r{k}", 70, y, 950, 62, [a, b, c, ""], [210, 390, 150, 200], size=22))
    els.append(box(f"ok{k}", 830, y + 9, 176, 44, "Invalid site" if k == 3 else "Updated", "", "red" if k == 3 else "green", op=0, ts=18, pad=8))
els.append(text("syn", 70, 545, "Synthetic data", 18, "Regular", "#7A879F"))
chips = ["Cutover and wave loads", "Bulk corrections by administrators", "Test data", "Reconciliation extracts"]
for k, cp in enumerate(chips):
    els.append(box(f"ch{k}", 1100, 30 + 100 * k, 620, 80, cp, "", "blue", op=0, ts=24))
els += [box("warn", 1100, 440, 620, 200, "A weekly sheet = an interface", "Unattended, scheduled or audited work deserves a REST or MIF design", "amber", op=0, ts=28, bs=22),
        box("prac", 1100, 440, 620, 200, "Run sheets safely", "Version control · names by wave and date · a dedicated user with an API key", "navy", op=0, ts=28, bs=22)]
S.append({"id": "08", "scenes": [{"chrome": "full", "title": "Where MxLoader fits", "elements": els,
 "steps": [fade("showing each row's result", ["ok0"]), fade("showing each row's result +1.2s", ["ok1"]),
           fade("showing each row's result +2.4s", ["ok2"]), fade("showing each row's result +3.6s", ["ok3"]),
           fade("showing each row's result +4.8s", ["ok4"]),
           fade("cutover and wave loads", ["ch0"]), fade("bulk corrections", ["ch1"]), fade("test data", ["ch2"]), fade("reconciliation extracts", ["ch3"]),
           fade("If a sheet runs every week", ["warn"]), fade("Keep sheets under version control", ["warn"], 0, 0.4),
           fade("Keep sheets under version control", ["prac"])]}]})

# ---------------- 09 Risks
cols = [(40, "REST API fails loudly", "red", [("A time-out after a successful save", "Fix: pass your own reference in a unique field", "A time-out after a successful save"),
                                              ("PATCH with a partial child array", "Fix: use the MERGE patch type", "A PATCH with a partial"),
                                              ("Bulk reports success, items failed", "Fix: read every item's status", "A bulk call can report"),
                                              ("One shared API key", "One leak exposes every interface", "And one shared API key")]),
        (610, "MIF fails quietly", "amber", [("One bad message stops a sequential queue", "Fix: monitor depth and errors", "One bad message stops"),
                                             ("An older change overwrites a newer one", "On a continuous queue: keep order where it matters", "A continuous queue can let"),
                                             ("Partners that wrote directly to JMS", "May need a new route after the move", "And Maximo 7.6 partners")]),
        (1180, "MxLoader fails when used as an interface", "blue", [("A weekly sheet becomes an interface", "No owner and no audit trail", "MxLoader fails when")])]
els, steps, colids = [], [], []
for ci, (x, head, sty, items) in enumerate(cols):
    ids = [f"h{ci}"]
    els.append(box(f"h{ci}", x, 15, 540, 80, head, "", sty, ts=24))
    for k, (t, b, at) in enumerate(items):
        i = f"p{ci}{k}"; ids.append(i)
        els.append(box(i, x, 115 + 118 * k, 540, 104, t, b, op=0, ts=22, bs=19, pad=18))
        steps.append(fade(at, [i]))
    colids.append(ids)
steps += [fade("MIF fails quietly", colids[0], 0.48), fade("MxLoader fails when", colids[1], 0.48)]
S.append({"id": "09", "scenes": [
 {"chrome": "full", "title": "Risks and pitfalls to plan for", "end": "So name three owners", "elements": els, "steps": steps},
 {"chrome": "full", "title": "Name three owners from day one", "start": "So name three owners", "elements": [
   box("o1", 50, 120, 530, 360, "Owner 1", "Watches queues and errors", "navy", op=0, ts=34, bs=28),
   box("o2", 615, 120, 530, 360, "Owner 2", "Rotates API keys", "navy", op=0, ts=34, bs=28),
   box("o3", 1180, 120, 530, 360, "Owner 3", "Runs the regression suite after each update", "navy", op=0, ts=34, bs=28)],
  "steps": [fade("who watches queues", ["o1"]), fade("who rotates API keys", ["o2"]), fade("who runs the regression suite", ["o3"])]}]})

# ---------------- 10 Decision guide (tall world, pans down)
Q = [("One-off, or run by an administrator?", "MxLoader, or REST file import with the async option for large files", "One: is it", "Then use MxLoader"),
     ("Does the caller need the result now, and can it retry and handle errors?", "REST API, synchronous: bulk for batches, idempotent keys. Cannot handle errors? Middleware with queues and retries in front", "Two: does", "Then use the REST API"),
     ("Must changes to the same record keep their order?", "MIF sequential queue, ideally one per partner", "Three: must", "Then use a MIF sequential"),
     ("High volume or bursts?", "Continuous queue or Kafka, with an error queue and reprocessing", "Four: high", "Then use a continuous queue")]
els, steps = [], []
for k, (q, a, at_q, at_a) in enumerate(Q):
    y = 40 + 220 * k
    els += [box(f"q{k}", 60, y, 640, 150, f"{k+1}   {q}", "", "blue", op=1 if k == 0 else 0.48, ts=26, align="left", pad=28),
            arrow(f"ya{k}", 706, y + 75, 814, y + 75, op=0), text(f"yt{k}", 722, y + 30, "Yes", 22, "Bold", "#1E9A62", op=0),
            box(f"a{k}", 820, y, 880, 150, a, "", "green", op=0, ts=24, align="left", pad=28)]
    if k < 3: els += [arrow(f"n{k}", 380, y + 156, 380, y + 214, op=1 if k == 0 else 0.48), text(f"nt{k}", 396, y + 168, "No", 22, "Bold", "#7A879F", op=1 if k == 0 else 0.48)]
    if k > 0: steps.append(fade(at_q, [f"q{k}", f"n{k-1}", f"nt{k-1}"] + ([f"n{k}", f"nt{k}"] if k < 3 else [])))
    steps += [fade(at_a, [f"ya{k}", f"yt{k}", f"a{k}"]), cam(at_q, [f"q{k}", f"a{k}"], 1.15, padx=60)]
els += [arrow("n3", 380, 856, 380, 914, op=0.48),
        box("none", 60, 920, 1640, 120, "None applies: prefer REST for new work, and keep MIF that already works", "", "dashed", op=0.48, ts=26)]
steps += [fade("If none applies", ["none", "n3"]), cam("If none applies", ["q3", "a3", "none"], 1.0, padx=60),
          cam("Record the four answers", "full", dur=1.8)]
steps[1:1] = []
S.append({"id": "10", "scenes": [{"chrome": "full", "title": "The decision guide", "world": [1760, 1080], "elements": els,
  "steps": [cam("start", ["q0", "a0"], 1.15, 0.01, padx=60)] + steps}]})

# ---------------- 11 Hybrid
sp = [("pt", 40, 30, "Service portal", "Creates requests over REST and shows the number at once", "A service portal"),
      ("fa", 40, 290, "Field app", "Looks up assets", "A field app"),
      ("mx", 40, 550, "MxLoader", "Cutover loads run by an administrator", "an administrator runs cutover"),
      ("fi", 1280, 30, "Finance and ERP", "Costs through a publish channel", "Costs flow to finance"),
      ("md", 1280, 290, "Master data", "Arrives through a queued enterprise service", "master data arrives"),
      ("il", 1280, 550, "Integration layer", "Keeps mapping and retries out of Manage", "An integration layer")]
els = [box("mm", 690, 260, 380, 170, "Maximo Manage", "", "navy", ts=34)]; steps = []
for i, x, y, t, b, at in sp:
    els.append(box(i, x, y, 440, 130, t, b, op=0.48, ts=24, bs=19))
    x1 = x + 440 if x < 690 else x; xm = 690 if x < 690 else 1070
    els.append(arrow(f"a{i}", x1 + (6 if x < 690 else -6), y + 65, xm - (6 if x < 690 else -6), 345 + (y - 290) * 0.25, op=0.48))
    steps.append(fade(at, [i, f"a{i}"]))
els.append(box("lab", 520, 40, 720, 150, "Synchronous at the edge", "Asynchronous at the core", "blue", op=0, ts=30, bs=26))
steps += [cam("A service portal", ["pt", "fa", "mm"], 1.25), cam("Costs flow to finance", ["mm", "fi", "md"], 1.25),
          cam("an administrator runs cutover", ["mx", "mm", "il"], 1.0), cam("The pattern that works", "full", dur=1.6),
          fade("The pattern that works", ["lab"])]
S.append({"id": "11", "scenes": [{"chrome": "full", "title": "Most landscapes are hybrid", "elements": els, "steps": steps}]})

# ---------------- 12 Steps
st = [("1  Inventory", "Every channel, service, end point, cron task and MxLoader sheet", "Inventory every channel"),
      ("2  Classify", "Synchronous or asynchronous, with order, volume and who fixes errors", "Classify each"),
      ("3  Prepare", "Object structures, an integration user and an API key per partner", "Prepare object structures"),
      ("4  Run alongside", "The new path next to MIF, compared record by record", "Run the new path"),
      ("5  Cut over and retire", "One interface at a time, with regression evidence", "Then cut over")]
els, steps = [], []
for k, (t, b, at) in enumerate(st):
    x = 20 + 345 * k
    els.append(box(f"s{k}", x, 30, 310, 300, t, b, "blue" if k == 0 else None, op=1 if k == 0 else 0.48, ts=26, bs=21, pad=26))
    if k < 4: els.append(arrow(f"sa{k}", x + 314, 180, x + 341, 180, op=0.6))
    if k > 0: steps.append(fade(at, [f"s{k}"]))
els += [box("start1", 20, 380, 830, 140, "Start with", "Interfaces already synchronous in spirit: lookups and portal requests", "green", op=0, ts=26, bs=21),
        box("leave", 880, 380, 830, 140, "Leave on MIF for now", "Stable, queued finance and master data flows, until a partner change gives a reason", "amber", op=0, ts=26, bs=21),
        box("ext", 430, 555, 900, 100, "Extend, do not replace", "", "navy", op=0, ts=32)]
steps = [cam("start", ["s0", "s1", "s2"], 1.25, 0.01)] + steps + [cam("Run the new path", ["s2", "s3", "s4"], 1.25),
         cam("Start with interfaces", "full", dur=1.6), fade("Start with interfaces", ["start1"]), fade("Leave stable", ["leave"]),
         fade("Many MIF channels remain", ["ext"])]
S.append({"id": "12", "scenes": [{"chrome": "full", "title": "Extending from MIF to the REST API, step by step", "elements": els, "steps": steps}]})

# ---------------- 13 Tests
rest = [("T01  Valid create", "Success and the new record's location", "a valid create returns"),
        ("T02  Invalid site", "Rejected; nothing is saved", "an invalid site is rejected"),
        ("T03  Same create sent twice", "No duplicate", "the same create sent twice"),
        ("T04  Bulk of 100, three invalid", "Each item reported", "a bulk of one hundred"),
        ("T05  Revoked key", "Refused", "a revoked key is refused")]
mif = [("T08  Sequential queue, bad message", "Stops, then resumes after the fix", "a sequential queue stops"),
       ("T09  Continuous queue, bad message", "Moved to the error queue", "a continuous queue moves it"),
       ("T10  Slow invocation channel", "Times out with a clear message", "a slow invocation channel")]
els = [text("hr", 40, 10, "REST API", 28, "Bold"), text("hm", 920, 10, "MIF", 28, "Bold")]; steps = []
for k, (t, b, at) in enumerate(rest):
    els.append(box(f"r{k}", 40, 60 + 112 * k, 820, 96, t, b, "green", op=0, ts=24, bs=20, align="left", pad=26)); steps.append(fade(at, [f"r{k}"]))
for k, (t, b, at) in enumerate(mif):
    els.append(box(f"m{k}", 920, 60 + 112 * k, 800, 96, t, b, "green", op=0, ts=24, bs=20, align="left", pad=26)); steps.append(fade(at, [f"m{k}"]))
runner = "T01  passed   212 ms\nT02  passed   188 ms\nT03  passed   240 ms\nT04  passed   1.9 s\nT05  passed   95 ms\nT08  passed   3.1 s\nT09  passed   2.4 s\nT10  passed   5.0 s"
S.append({"id": "13", "scenes": [
 {"chrome": "full", "title": "Tests that prove each route", "end": "Keep the suite in a Postman collection", "elements": els, "steps": steps},
 {"chrome": "full", "title": "Tests that prove each route", "start": "Keep the suite in a Postman collection", "elements": [
   box("pc", 40, 60, 520, 170, "Postman collection and data sets", "Happy path, invalid data, duplicates, volume", "navy", ts=26, bs=20),
   arrow("pa", 300, 236, 300, 314),
   box("nw", 40, 320, 520, 150, "Pipeline (Newman)", "Runs after every update", "blue", op=0, ts=26, bs=21),
   arrow("pb", 566, 395, 694, 300, op=0),
   box("tw", 700, 190, 460, 200, "Test Manage workspace", "REST API, enterprise services, publish channels", ts=26, bs=20),
   box("ev", 700, 440, 460, 150, "Results kept as evidence", "", "green", op=0, ts=26),
   {"id": "win", "type": "window", "x": 1220, "y": 30, "w": 500, "h": 600, "title": "Collection runner (mock-up)", "opacity": 0},
   text("res", 1260, 110, runner, 24, "Medium", "#1E9A62", op=0),
   text("syn", 1260, 560, "Synthetic results", 18, "Regular", "#7A879F", op=0)],
  "steps": [fade("run it with Newman", ["nw", "pb"]), fade("run it with Newman +1s", ["win", "res", "syn"]),
            fade("keep the results as evidence", ["ev"])]}]})

# ---------------- 14 Estimator, what good looks like, end card
est = [("Portal service requests", "REST API", "Low"), ("Finance cost postings", "MIF publish channel", "Medium"),
       ("Master data", "MIF sequential queue", "Medium"), ("Meter readings", "Kafka, continuous", "Low"), ("Cutover loads", "MxLoader", "Low")]
els = [{"id": "win", "type": "window", "x": 40, "y": 30, "w": 1010, "h": 610, "title": "SCAITECHS route estimator (mock-up)"},
       row("hd", 70, 105, 950, 58, ["Interface (synthetic)", "Route", "Risk"], [420, 330, 200], header=True, size=22)]
for k, (a, b, c) in enumerate(est):
    els.append(row(f"e{k}", 70, 172 + 70 * k, 950, 62, [a, b, c], [420, 330, 200], op=0, size=22))
els += [box("tl0", 1100, 30, 620, 90, "Throughput", "Apache JMeter or Grafana k6", "blue", op=0, ts=22, bs=19),
        box("tl1", 1100, 135, 620, 90, "Object structures", "Swagger pages of your own Manage", "blue", op=0, ts=22, bs=19),
        box("tl2", 1100, 240, 620, 90, "Tests", "Postman", "blue", op=0, ts=22, bs=19),
        box("rep", 1100, 370, 620, 270, "One-page report", "Routes, capacity and risk scores for the design review", "navy", op=0, ts=30, bs=22)]
steps = [fade("Measure throughput", ["tl0"]), fade("explore object structures", ["tl1"]), fade("build the tests in Postman", ["tl2"]),
         fade("applies the decision guide", ["e0", "e1"]), fade("to your interface list", ["e2", "e3", "e4"]),
         fade("produces a one-page report", ["rep"])]
good = [("A route decision for every interface", "With its reasons", "a route decision for every interface"),
        ("One object structure and integration user per partner", "", "one object structure and integration user"),
        ("Monitored queues where they matter", "", "monitored queues where they matter"),
        ("A regression suite after every update", "", "a regression suite after every update")]
gel = [box(f"g{k}", 160, 40 + 150 * k, 1440, 120, "✓   " + t, b, "green", op=0, ts=30, bs=22, align="left", pad=40) for k, (t, b, at) in enumerate(good)]
import re as _re
narr14 = None
for _l in open(os.path.join(HERE, "script.md"), encoding="utf-8"):
    _c = [x.strip() for x in _l.strip().strip("|").split("|")]
    if _l.startswith("|") and len(_c) >= 7 and _c[0] == "14": narr14 = _c[5]
# captions show the web address as written; the voice says "sky techs dot com" through the SSML
narr14 = narr14.replace("scaitechs dot com", "www.scaitechs.com")
S.append({"id": "14", "narration": narr14, "scenes": [
 {"chrome": "full", "title": "A free estimator for your interface list", "end": "What good looks like", "elements": els, "steps": steps},
 {"chrome": "full", "title": "What good looks like", "start": "What good looks like", "end": "The full guide", "elements": gel,
  "steps": [fade(at, [f"g{k}"]) for k, (t, b, at) in enumerate(good)]},
 {"chrome": "dark", "layout": "endscreen", "start": "The full guide", "end": "end",
  "title": "Read the full guide", "subtitle": "Every diagram and the free estimator at www.scaitechs.com/insights", "note": "Episode 2: Maximo and Maximo Application Suite integration patterns that hold up"}]})

# ---------------- end-screen hold (no narration): keeps the last ~20 s clear for YouTube end-screen elements
S.append({"id": "99", "narration": "", "hold": 12.0, "scenes": [
 {"chrome": "dark", "layout": "endscreen", "title": "Read the full guide", "subtitle": "Every diagram and the free estimator at www.scaitechs.com/insights", "note": "Episode 2: Maximo and Maximo Application Suite integration patterns that hold up"}]})

spec = {"series_label": "Maximo Application Suite 9 · Integration", "script": "script.md", "sections": S}
json.dump(spec, open(os.path.join(HERE, "spec.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("spec.json written:", len(S), "sections")
