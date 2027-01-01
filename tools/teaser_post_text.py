#!/usr/bin/env python3
"""LinkedIn post text for a teaser (v1.0, 13 Dec 2026).
Writes episodes/<ep>/teaser/<TeaserName>_LinkedIn_Post.txt next to the teaser: hook, three bullets, a pointer to
the full video (link goes in the first comment), 3-5 hashtags. Plain text, British English, first person singular.
usage: python3 tools/teaser_post_text.py episodes/evo_ep02 [...]"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import legal_notes  # noqa: E402

TAGS = {"maximo": ["#IBMMaximo", "#MaximoApplicationSuite", "#EAM", "#AssetManagement"],
        "mri": ["#MRIEvolution", "#CAFM", "#FacilitiesManagement", "#AssetManagement"],
        "powerbi": ["#PowerBI", "#DataVisualisation", "#CAFM", "#Reporting"],
        "oracle": ["#Oracle", "#DatabaseMigration", "#DataEngineering"],
        "java": ["#Java", "#SoftwareDevelopment", "#Integration"],
        "devops": ["#AzureDevOps", "#Jira", "#DevOps", "#Delivery"]}

def post(ep):
    td = os.path.join(ep.rstrip("/"), "teaser")
    d = json.load(open(os.path.join(td, "teaser.json"), encoding="utf-8"))
    theme = d.get("theme") or "maximo"
    bullets = d["points"][:3]
    lines = [d["hook"], "",
             f"In this short intro to {d['series']}{', ' + d['episode_label'] if d['episode_label'] else ''}, \"{d['title']}\":"]
    lines += [f"• {p['title']}: {p['line']}" for p in bullets]
    lines += ["", d["why"], "",
              "The full video is linked in the first comment. I'd be glad to hear how you handle this on your own estates.",
              "", " ".join(TAGS.get(theme, TAGS["maximo"])[:4] + ["#SCAITECHS"])]
    lines = [legal_notes.description_with_notes("\n".join(lines), d.get("lang", "en"), "voice", limit=3000),   # the teaser has an AI voice
              "", "First comment: Full video: [LINK TO FULL VIDEO]"]
    out = os.path.join(td, f"{d['name']}_LinkedIn_Post.txt")
    open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(out)

if __name__ == "__main__":
    for e in sys.argv[1:]:
        post(e)
