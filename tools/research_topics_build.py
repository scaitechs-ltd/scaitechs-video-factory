#!/usr/bin/env python3
"""Build data/research_topics.json: one research topic per published series episode (v1.0, 21 Dec 2026).

  python3 tools/research_topics_build.py            # rewrite data/research_topics.json
  python3 tools/research_topics_build.py --check    # exit 1 if the file is out of date

Episodes that are the same video in two folders (e.g. episode02 and a2_int_ep02, evom_ep01 and a2_evom_ep01) become
ONE topic (tools key: canonical folder name) whose "paths" list both scripts, so the sweep researches the subject once and compares against both.
Hand edits to "keywords" and "priority" in the existing file are kept when the file is rebuilt.
Only public material is referenced here: episode titles and the paths of scripts already in this public repository.
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "research_topics.json")

# series code, folder prefixes, series name, base search keywords
SERIES = [
    ("MAS92", ("mas92_",), "Moving to Maximo Application Suite 9.2",
     ["IBM Maximo Application Suite 9.2", "MAS 9.2 upgrade", "Maximo 7.6.1.2 end of support", "Db2 for Maximo",
      "OpenShift Maximo"]),
    ("INT", ("a2_int_", "episode0", "video01_v3"), "Maximo and MAS 9 integration",
     ["Maximo Integration Framework MIF", "Maximo REST API JSON", "MAS 9 integration", "Maximo Kafka", "MxLoader"]),
    ("EVOM", ("evom_", "a2_evom_"), "Maximo 7.6.1.2 to MRI Evolution migration",
     ["MRI Evolution", "Maximo to MRI Evolution migration", "CAFM data migration", "data reconciliation"]),
    ("EVO", ("evo_",), "MRI Evolution v7 practice",
     ["MRI Evolution v7", "MRI Software Evolution CAFM", "MRI Evolution Go", "MRI Evolution Reach"]),
    ("SUP", ("sup_",), "Level 1 to Level 3 support and hypercare for CAFM / EAM",
     ["CAFM support model", "EAM hypercare", "ITIL L1 L2 L3 support", "go-live hypercare"]),
    ("AI92", ("ai92_",), "AI in Maximo Application Suite 9.2",
     ["Maximo AI assistant", "Maximo MCP server", "Maximo Condition Insight", "Maximo AI Service",
      "Maximo Reliability Strategies"]),
    ("NT", ("a2_nt", "nt_"), "New-topic guides (Maximo, MRI Evolution, reporting, mobilisation)",
     ["CAFM", "EAM"]),
    ("BSAD", ("bsad_",), "Building safety and asset data (UK)",
     ["Building Safety Act golden thread", "Building Safety Regulator", "CAFM compliance records", "SFG20",
      "asset register data quality"]),
]

def title_keywords(title, limit=6):
    out = []
    phrases = re.findall(r"(?:IBM )?Maximo Application Suite 9\.2|MRI Evolution(?: v7| Go| Reach)?|Power BI|"
                         r"Condition Insight|MCP Server|Golden Thread|Building Safety Regulator|SFG20|MxLoader|"
                         r"BIRT|Cognos|OpenShift|DB2|ORACLE|SQL SERVER|Azure|AWS|Start Centers?|Automation Scripts|"
                         r"Instruction Sets|Location Strategies|Job Plans|Hypercare|REST API|MIF", title, flags=re.I)
    for p in phrases:
        if p.lower() not in [o.lower() for o in out]:
            out.append(p)
    if re.search(r"Maximo", title) and not any("maximo" in o.lower() for o in out):
        out.append("IBM Maximo")
    if re.search(r"\bMRI\b", title) and not any("mri" in o.lower() for o in out):
        out.append("MRI Concept" if "Concept" in title else "MRI Evolution")
    return out[:limit]


def canonical(folder):
    """Same video in two folders -> same key: a2_int_ep02 = episode02 = int_ep02, a2_nt01 = nt_01 -> nt01."""
    f = re.sub(r"^a2_", "", folder)
    f = re.sub(r"^episode(\d+)$", r"int_ep\1", f)
    f = re.sub(r"^video(\d+)_v\d+$", r"int_video\1", f)
    f = re.sub(r"^nt_?(\d+)$", lambda m: f"nt{int(m.group(1)):02d}", f)
    return f


def dedup(items):
    out = []
    for i in items:
        if not any(i.lower() == o.lower() or i.lower() in o.lower() for o in out):
            out.append(i)
    return out


def series_of(folder):
    for code, prefixes, name, kw in SERIES:
        if folder.startswith(prefixes):
            return code, name, kw
    return None


def build():
    old = {}
    if os.path.exists(OUT):
        for t in json.load(open(OUT, encoding="utf-8")).get("topics", []):
            old[t["id"]] = t
    groups = {}
    for ep in sorted(glob.glob(os.path.join(ROOT, "episodes", "*", "episode.json"))):
        folder = os.path.basename(os.path.dirname(ep))
        s = series_of(folder)
        if not s:
            continue
        try:
            title = json.load(open(ep, encoding="utf-8")).get("title", "").strip()
        except ValueError:
            continue
        if not title:
            continue
        code, sname, skw = s
        key = (code, canonical(folder))
        paths = [os.path.relpath(p, ROOT) for p in [os.path.join(os.path.dirname(ep), "script.md")] if os.path.exists(p)]
        g = groups.setdefault(key, {"series": code, "series_name": sname, "title": title, "folders": [], "paths": [],
                                    "series_keywords": skw})
        g["folders"].append(folder)
        g["paths"] += paths
        # prefer the newer "a2_"/v3 folder's (longer, more explicit) title
        if len(title) > len(g["title"]):
            g["title"] = title
    topics = []
    for (code, _), g in sorted(groups.items(), key=lambda kv: kv[0]):
        tid = canonical(g["folders"][0]).replace("_", "-")
        prev = old.get(tid, {})
        topics.append({
            "id": tid,
            "series": code,
            "series_name": g["series_name"],
            "title": g["title"],
            "keywords": prev.get("keywords") or dedup(title_keywords(g["title"]) + g["series_keywords"])[:6],
            "episodes": sorted(g["folders"]),
            "paths": sorted(set(g["paths"])),
            "priority": prev.get("priority", 2 if code in ("MAS92", "AI92", "BSAD") else 1),
        })
    return {"version": "1.0",
            "note": "Built by tools/research_topics_build.py from episodes/*/episode.json. One topic per subject; "
                    "edit keywords/priority by hand (kept on rebuild). priority 2 = fast-moving subject, swept first "
                    "when equally due.",
            "topics": topics}


def main():
    data = build()
    text = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    if "--check" in sys.argv:
        same = os.path.exists(OUT) and open(OUT, encoding="utf-8").read() == text
        print("research_topics.json up to date" if same else "research_topics.json out of date")
        sys.exit(0 if same else 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(text)
    by = {}
    for t in data["topics"]:
        by[t["series"]] = by.get(t["series"], 0) + 1
    print(f"{len(data['topics'])} topics: " + ", ".join(f"{k} {v}" for k, v in sorted(by.items())))


if __name__ == "__main__":
    main()
