"""Turn a SCAITECHS Article Drafter result (Zapier run output JSON) into article .md + article_pdf.py spec.

v1.0, 14 Dec 2026 (autopilot). Usage:
    python tools/draft_to_spec.py run_output.json out_dir [--series "BIRT and MAS 9.2 series"] [--doc "Document 2 of 7"] [--theme maximo]
Writes out_dir/<CODE>_article.md, out_dir/<CODE>_spec.json, and the side files (sources, review, images).
Then: python tools/article_pdf.py out_dir/<CODE>_spec.json out_dir/<CODE>_PDF.pdf
No content lives in this tool; drafts stay private until they pass review.
"""
import argparse, json, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import legal_notes  # noqa: E402


def find_output(o):
    if isinstance(o, dict):
        if "article" in o and "pdf_pages" in o:
            return o
        for v in o.values():
            r = find_output(v)
            if r:
                return r
    if isinstance(o, list):
        for v in o:
            r = find_output(v)
            if r:
                return r
    return None


def mermaid_clean(src):
    src = src.replace("\\n", "<br/>")
    src = re.sub(r"\[([^\]]*)\]", lambda m: "[" + m.group(1).replace("\n", "<br/>") + "]", src)
    src = re.sub(r"\{([^}]*)\}", lambda m: "{" + m.group(1).replace("\n", "<br/>") + "}", src)
    return src.replace("flowchart TD", "flowchart LR").replace("graph TD", "graph LR")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_output")
    ap.add_argument("out_dir")
    ap.add_argument("--series", default="SCAITECHS LTD")
    ap.add_argument("--doc", default="")
    ap.add_argument("--theme", default="maximo")
    ap.add_argument("--lang", default="en")
    a = ap.parse_args()
    raw = open(a.run_output).read()
    out = find_output(json.loads(raw[raw.find("{"):]))
    if not out:
        raise SystemExit("no drafter output found")
    os.makedirs(a.out_dir, exist_ok=True)
    art = out["article"]
    code = out.get("code") or re.sub(r"\W", "", art.split("\n")[0])[:6]
    title = art.split("\n")[0].lstrip("# ").strip()
    m = re.search(r"\*Version ([\d.]+) - last updated (.+?)\*", art)
    version, date = (m.group(1), m.group(2)) if m else ("1.0", "")
    art = legal_notes.description_with_notes(art, a.lang, None, limit=None, hashtags_last=False) + "\n"   # protection line; an image that is AI gets its own note
    open(os.path.join(a.out_dir, f"{code}_article.md"), "w").write(art)
    for k in ("sources", "review", "images", "changes", "diagrams", "pdf_pages"):
        open(os.path.join(a.out_dir, f"{code}_{k}.md"), "w").write(out.get(k) or "")

    dmap = {}
    for dm in re.finditer(r"### Diagram \d+\s*[—-]+\s*Page (\d+)\s*\n\*\*Caption:\*\*\s*(.*?)\n+```mermaid\n(.*?)```", out.get("diagrams", ""), re.S):
        cap = dm.group(2).strip()
        if len(cap) > 80:
            cap = cap[: cap.rfind(" ", 0, 80)] + "."
        dmap[int(dm.group(1))] = (cap, mermaid_clean(dm.group(3)))
    pages = []
    for b in re.split(r"\n(?=\d+\. \*\*Page )", out["pdf_pages"].strip()):
        pm = re.match(r"\d+\. \*\*Page (\d+): (.*?)\*\*\s*\n(.*)", b, re.S)
        if not pm:
            continue
        n = int(pm.group(1))
        pts, take = [], ""
        for line in pm.group(3).split("\n"):
            l = line.strip()
            if not l.startswith("- "):
                continue
            l = l[2:].replace("`", "")
            if l.startswith("**Takeaway:**"):
                take = l.replace("**Takeaway:**", "").strip()
                continue
            pts.append(l.replace("**", ""))
        p = {"title": re.sub(r"\s*\(with Diagram \d+\)", "", pm.group(2)), "points": pts, "takeaway": take}
        if n in dmap:
            p["caption"], p["diagram"] = dmap[n]
        pages.append(p)
    sub = " · ".join(x for x in (a.series, a.doc, "By the SCAITECHS LTD architecture team") if x)
    spec = {"code": code, "title": title, "subtitle": sub, "version": version, "date": date, "theme": a.theme, "lang": a.lang, "pages": pages}
    json.dump(spec, open(os.path.join(a.out_dir, f"{code}_spec.json"), "w"), indent=1, ensure_ascii=False)
    words = len(art.split())
    print(json.dumps({"code": code, "title": title, "version": version, "pages": len(pages),
                      "diagrams": sum("diagram" in p for p in pages), "words": words,
                      "over_limit": words > 2600, "verdict": out.get("verdict"), "revised": out.get("revised")}))


if __name__ == "__main__":
    main()
