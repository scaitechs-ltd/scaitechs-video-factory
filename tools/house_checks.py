#!/usr/bin/env python3
"""SCAITECHS house checks for PUBLIC text (v1.0, 21 Dec 2026). Deterministic: no AI, no key, no network.

Used by tools/post_publish_review.py (the post-publish auto-review loop) on every public surface of a video:
title, YouTube description, captions (SRT), approved narration, SSML (what the voice says), short/reel text,
LinkedIn post text and the live website page text.

Each finding: {"rule", "severity", "surface", "loc", "hash", "fix"}; it NEVER carries the matched text, because the
review log is committed to this public repository (a confidentiality hit must not be republished by its own log).
"hash" is sha256(matched text)[:12], so the same hit can be recognised across runs without storing it.

Private deny list (client / end-client / agency / colleague / contract names): never stored in this public repo.
It is read from the environment variable REVIEW_DENY_TERMS (GitHub secret of the same name, one term or regular
expression per line) or from a file passed with --deny. Without it the confidentiality rule reports
"deny_list_missing" once (LOW) and the website's own confidentiality gate (private repo) remains the backstop.

Severity: HIGH = privacy / confidential data, wrong or missing legal lines (disclaimer, AI notice, MRI
non-affiliation line), inappropriate wording, a hint at current contract work. MEDIUM = house style that a viewer
would notice (episode numbers, bare "MAS", "Db2", brand pronunciation). LOW = cosmetic.
Deterministic fixers (fix_text) exist for the rules marked fixable; everything else goes to the AI minimal-fix step.

usage: python3 tools/house_checks.py <file> --surface description [--deny list.txt] [--json]
Provided as internal tooling without warranty. SCAITECHS LTD.
"""
import argparse, hashlib, json, os, re, sys

VERSION = "house_checks v1.0"

COMPANY_EMAILS = {"info@scaitechs.com", "noreply@scaitechs.com", "privacy@scaitechs.com"}
COMPANY_PHONES = {"+442045770568", "02045770568"}
PUBLIC_HELPLINES = {"08088088000", "0800111999"}   # Lifeline (Northern Ireland) and the UK gas emergency line, named in the People First articles

DISCLAIMER_RX = re.compile(r"general information|not (?:constitute )?professional advice|accepts? no (?:responsibility|liability)|no responsibility"
                           r"|(?:scopo informativo|informazioni) (?:solo )?general|non (?:costituisc\w+ )?(?:una )?consulenza professionale|non si assume alcuna responsabilit"
                           r"|informaci[oó]n (?:de car[aá]cter )?general|no (?:constituye )?asesoramiento profesional|no asume ninguna responsabilidad"
                           r"|information g[eé]n[eé]rale|(?:ne constitue|et non|pas) (?:pas )?(?:un )?conseil professionnel|d[eé]cline toute responsabilit", re.I)
AI_NOTICE_RX = re.compile(r"AI[- ]generated|synthetic voice|AI presenter|AI voice|voice (?:is|was) (?:generated|synthetic)"
                          r"|generat[aeio] (?:interamente )?(?:con|da|dall|tramite) ?.{0,3}(?:l.)?(?:IA|AI|intelligenza artificiale)\b|intelligenza artificiale"
                          r"|generad[ao]s? (?:con|por|mediante) (?:una |la )?(?:IA|AI|inteligencia artificial)\b|inteligencia artificial"
                          r"|g[eé]n[eé]r[eé]e?s? par (?:une |l.)?(?:IA|AI|intelligence artificielle)\b|intelligence artificielle", re.I)
INDEPENDENT_RX = re.compile(r"not affiliated|independent of|is independent|no affiliation|not endorsed"
                            r"|[eè] indipendente|non [eè] affiliata|es independiente|no est[aá] afiliad|est ind[eé]pendante?|n.est affili", re.I)
MRI_RX = re.compile(r"\bMRI\b")

STD_DISCLAIMER = ("Disclaimer: general information only, not professional advice. SCAITECHS LTD accepts no responsibility for "
                  "errors, calculations, information or advice in this video or the article. Check every step against your own "
                  "release, licences and vendor documentation.")
STD_AI_NOTICE = "The narration voice, and any presenter shown, is AI-generated."   # data/legal_notes.json is added after this, at the upload (youtube_meta, youtube_upload)
STD_MRI_LINE = ("MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software "
                "or any other software vendor.")
STD_VENDOR_LINE = "Product names belong to their owners; SCAITECHS LTD is independent and not affiliated with any software vendor."

PUBLIC_TEXT = {"title", "description", "captions", "narration", "short", "reel", "linkedin", "article", "ssml"}
ON_SCREEN = {"title", "description", "captions", "article", "linkedin", "short", "reel"}   # written, not only spoken
LEGAL_LINES = {"description", "article"}

PROFANITY = re.compile(r"\b(fuck\w*|shit\w*|bastard\w*|bollocks|wank\w*|cunt\w*|retarded\w*)\b", re.I)

RULES = [
    # rule id, severity, surfaces (None = all public), regex, fixable deterministically
    ("personal_email", "HIGH", None, re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), True),
    ("personal_phone", "HIGH", None, re.compile(r"(?<![\w.:])(?:\+\d{2}[\s()0-9-]{8,16}\d|\b0\d{2,4}[\s-]?\d{3,4}[\s-]?\d{3,4}\b)"), False),
    ("uk_ni_number", "HIGH", None, re.compile(r"\b[A-CEGHJ-PR-TW-Z]{2}\s?\d{2}\s?\d{2}\s?\d{2}\s?[A-D]\b"), False),
    ("drive_link", "HIGH", None, re.compile(r"(?:docs|drive)\.google\.com/\S+"), True),
    ("drive_id", "HIGH", None, re.compile(r"(?<![A-Za-z0-9_-])1[A-Za-z0-9_-]{32}(?![A-Za-z0-9_-])"), True),
    ("current_contract", "HIGH", None, re.compile(r"\b(?:my|our) (?:current|present) (?:client|contract|engagement|employer|project)\b|\bfor my client\b", re.I), False),
    ("inappropriate", "HIGH", None, PROFANITY, False),
    ("internal_code", "MEDIUM", None, re.compile(r"\bSCX-[AR]-\d{4}-\d{4}\b|\b[JR]-\d{2,4}\b|\b[A-Z]{2,5}\d{0,2}_Ep\d{2}\b|_v\d+\.\d+\.(?:md|json|srt|ssml)\b"), True),
    ("episode_number", "MEDIUM", ON_SCREEN | {"narration"}, re.compile(r"\b(?:Episode|Ep\.?)\s?#?\d{1,3}\b|\bPart \d+ of \d+\b", re.I), True),
    ("db2_case", "MEDIUM", ON_SCREEN, re.compile(r"(?<![A-Za-z])(?:Db2|db2)(?![A-Za-z])"), True),
    ("oracle_case", "LOW", ON_SCREEN - {"captions"}, re.compile(r"\b(?:Oracle|SQL Server|Sql Server)\b(?! (?:Corporation|Cloud|Database@|Linux))"), True),
    ("bare_mas", "MEDIUM", ON_SCREEN, re.compile(r"(?<![A-Za-z0-9_\-/#])MAS(?![A-Za-z0-9_])"), True),
    ("bare_7_6", "MEDIUM", {"title"}, re.compile(r"(?<!Maximo )(?<![\d.])7\.6(?![\d.])"), False),
    ("go_leave", "MEDIUM", None, re.compile(r"\bGo[- ]Leave\b", re.I), True),
    ("retired_name", "MEDIUM", None, re.compile(r"\b(?:Hugo|Lucía|Lucia|Hana)\b|\bAlan(?= (?:is|will|says|asks|here))"), False),
]


def h(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:12]


def load_deny(path=None):
    raw = os.environ.get("REVIEW_DENY_TERMS", "")
    if path and os.path.exists(path):
        raw += "\n" + open(path, encoding="utf-8").read()
    out = []
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        try:
            out.append(re.compile(line if any(c in line for c in "\\[](|)?*+") else r"(?<![A-Za-z0-9])" + re.escape(line) + r"(?![A-Za-z0-9])",
                                  0 if len(line) <= 4 else re.I))
        except re.error:
            continue
    return out


def _loc(text, idx, surface):
    line = text.count("\n", 0, idx) + 1
    if surface == "captions":   # SRT cue number of that line
        before = text[:idx]
        cues = re.findall(r"(?m)^(\d+)\s*$", before)
        return f"cue {cues[-1] if cues else '?'}"
    return f"line {line}"


def check(text, surface, deny=None, legacy=False):
    """Findings for one public surface. legacy=True: content published before the v3 remake (no AI-notice rule in
    narration, see post_publish_review.py takedown scope)."""
    text = text or ""
    out = []

    def add(rule, sev, idx, matched, fix=""):
        out.append({"rule": rule, "severity": sev, "surface": surface, "loc": _loc(text, idx, surface), "hash": h(matched), "fix": fix})

    plain = re.sub(r"<[^>]+>", " ", text) if surface == "ssml" else text
    for rule, sev, surfaces, rx, _ in RULES:
        if surfaces is not None and surface not in surfaces:
            continue
        for m in rx.finditer(plain):
            s = m.group(0)
            if rule == "personal_email" and s.lower() in COMPANY_EMAILS:
                continue
            if rule == "personal_phone":
                digits = re.sub(r"[^\d+]", "", s).replace("(0)", "")
                if re.sub(r"\(0\)", "", s.replace(" ", "")).replace("-", "") in COMPANY_PHONES or digits in COMPANY_PHONES or digits in PUBLIC_HELPLINES \
                        or digits.replace("+440", "+44") in COMPANY_PHONES or re.fullmatch(r"\d{1,2}:\d{2}", s.strip()):
                    continue
                if surface == "captions" and re.search(r"-->", plain[max(0, m.start() - 20):m.end() + 20]):
                    continue
            add(rule, sev, m.start(), s)
    # private deny list: confidentiality (never logs which term matched)
    for rx in (deny or []):
        m = rx.search(plain)
        if m:
            add("confidential_term", "HIGH", m.start(), m.group(0), "replace with a generic sector term or remove")
    # brand pronunciation in what the voice says
    if surface == "ssml":
        spoken = re.sub(r"(?s)<!--.*?-->", lambda m: " " * len(m.group(0)), text)     # comments are not spoken
        ok = re.compile(r'<sub\s+alias="\s*sky[\s-]*te[a-z]*\s*"\s*>\s*SCAITECHS\s*</sub>', re.I)
        covered = [(m.start(), m.end()) for m in ok.finditer(spoken)]
        for m in re.finditer(r"SCAITECHS", spoken):
            if not any(a <= m.start() < b for a, b in covered):
                add("brand_spoken", "MEDIUM", m.start(), m.group(0), 'wrap as <sub alias="Sky Tecks">SCAITECHS</sub>')
        first = re.sub(r"<[^>]+>", " ", spoken).strip()[:60]
        if re.match(r"\s*(?:SCAITECHS|Sky Tecks)\b", first):
            add("opens_with_company", "MEDIUM", 0, first[:20])
    # legal lines on written surfaces
    if surface in LEGAL_LINES:
        if not DISCLAIMER_RX.search(plain):
            add("disclaimer_missing", "HIGH", len(plain), "no-disclaimer", "append the standard disclaimer")
        if not AI_NOTICE_RX.search(plain):
            add("ai_notice_missing", "HIGH", len(plain), "no-ai-notice", "append the AI-generated presenter and voice notice")
        if MRI_RX.search(plain) and not INDEPENDENT_RX.search(plain):
            add("mri_line_missing", "HIGH", len(plain), "no-mri-line", "append the MRI non-affiliation line")
        elif re.search(r"\b(?:IBM|Maximo|Microsoft|Azure|AWS|Red Hat|OpenShift)\b", plain) and not INDEPENDENT_RX.search(plain):
            add("vendor_line_missing", "MEDIUM", len(plain), "no-vendor-line", "append the vendor independence line")
    if surface == "narration" and not legacy and len(plain) > 1500 and not AI_NOTICE_RX.search(plain):
        add("ai_notice_narration", "MEDIUM", len(plain), "no-ai-notice-narration", "the end card narration should say the presenter and voice are AI-generated")
    return out


def fix_text(text, surface, findings):
    """Deterministic minimal fixes. Returns (new_text, list of rule ids fixed). Never adds claims: only
    house-style substitutions, removal of private identifiers, and the standard legal lines."""
    fixed = set()
    t = text
    rules = {f["rule"] for f in findings}
    if "db2_case" in rules:
        t2 = re.sub(r"(?<![A-Za-z])(?:Db2|db2)(?![A-Za-z])", "DB2", t)
        if t2 != t: t, _ = t2, fixed.add("db2_case")
    if "oracle_case" in rules:
        t2 = re.sub(r"\bOracle\b(?! (?:Corporation|Cloud|Database@|Linux))", "ORACLE", t)
        t2 = re.sub(r"\b(?:SQL Server|Sql Server)\b", "SQL SERVER", t2)
        if t2 != t: t, _ = t2, fixed.add("oracle_case")
    if "bare_mas" in rules:
        t2 = re.sub(r"(?<![A-Za-z0-9_\-/#])MAS(?![A-Za-z0-9_])", "Maximo Application Suite", t)
        if t2 != t: t, _ = t2, fixed.add("bare_mas")
    if "go_leave" in rules:
        t2 = re.sub(r"\bGo[- ]Leave\b", "Go-Live", t, flags=re.I)
        if t2 != t: t, _ = t2, fixed.add("go_leave")
    if "episode_number" in rules:
        t2 = re.sub(r"\b(?:Episode|Ep\.?)\s?#?\d{1,3} of (my|our|the)\b", r"This video in \1", t, flags=re.I)
        t2 = re.sub(r"\b[Ii]n (?:Episode|Ep\.?)\s?#?\d{1,3}\b", "in this series", t2)
        t2 = re.sub(r"\s*[|:,–-]?\s*\b(?:Episode|Ep\.?)\s?#?\d{1,3}\b\s*[|:,–-]?\s*", " ", t2, flags=re.I) if surface == "title" else t2
        t2 = re.sub(r"\b(?:Episode|Ep\.?)\s?#?\d{1,3}\b", "this video", t2, flags=re.I) if surface != "title" else t2
        t2 = re.sub(r"\bPart \d+ of \d+\b", "", t2)
        t2 = re.sub(r"[ \t]{2,}", " ", t2).strip() if surface == "title" else t2
        if t2 != t: t, _ = t2, fixed.add("episode_number")
    if "drive_link" in rules:
        t2 = re.sub(r"(?:https?://)?(?:docs|drive)\.google\.com/\S+", "", t)
        if t2 != t: t, _ = t2, fixed.add("drive_link")
    if "drive_id" in rules:
        t2 = re.sub(r"(?<![A-Za-z0-9_-])1[A-Za-z0-9_-]{32}(?![A-Za-z0-9_-])", "", t)
        if t2 != t: t, _ = t2, fixed.add("drive_id")
    if "internal_code" in rules:
        t2 = re.sub(r"\bSCX-[AR]-\d{4}-\d{4}\b|\b[JR]-\d{2,4}\b|_v\d+\.\d+\.(?:md|json|srt|ssml)\b", "", t)
        if t2 != t: t, _ = t2, fixed.add("internal_code")
    if "personal_email" in rules:
        t2 = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
                    lambda m: m.group(0) if m.group(0).lower() in COMPANY_EMAILS else "info@scaitechs.com", t)
        if t2 != t: t, _ = t2, fixed.add("personal_email")
    if "brand_spoken" in rules and surface == "ssml":
        parts = re.split(r"(?s)(<!--.*?-->)", t)
        t2 = "".join(p if p.startswith("<!--") else re.sub(r'(?<!>)\bSCAITECHS\b(?!\s*</sub>)', '<sub alias="Sky Tecks">SCAITECHS</sub>', p)
                     for p in parts)
        if t2 != t: t, _ = t2, fixed.add("brand_spoken")
    tail = []
    if "disclaimer_missing" in rules: tail.append(STD_DISCLAIMER); fixed.add("disclaimer_missing")
    if "ai_notice_missing" in rules and surface in LEGAL_LINES: tail.append(STD_AI_NOTICE); fixed.add("ai_notice_missing")
    if "mri_line_missing" in rules: tail.append(STD_MRI_LINE); fixed.add("mri_line_missing")
    elif "vendor_line_missing" in rules: tail.append(STD_VENDOR_LINE); fixed.add("vendor_line_missing")
    if tail:
        t = t.rstrip() + "\n\n" + "\n".join(tail) + "\n"
    return t, sorted(fixed)


DETERMINISTIC_FIXABLE = {"db2_case", "oracle_case", "bare_mas", "go_leave", "episode_number", "drive_link", "drive_id",
                         "internal_code", "personal_email", "brand_spoken", "disclaimer_missing", "ai_notice_missing",
                         "mri_line_missing", "vendor_line_missing"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--surface", required=True, choices=sorted(PUBLIC_TEXT))
    ap.add_argument("--deny")
    ap.add_argument("--legacy", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    res = check(open(a.file, encoding="utf-8").read(), a.surface, load_deny(a.deny), a.legacy)
    if a.json:
        print(json.dumps(res, indent=1))
    else:
        counts = {}
        for f in res:
            counts[f"{f['severity']}:{f['rule']}"] = counts.get(f"{f['severity']}:{f['rule']}", 0) + 1
        print(f"{os.path.basename(a.file)} [{a.surface}]: {len(res)} finding(s) {json.dumps(counts)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
