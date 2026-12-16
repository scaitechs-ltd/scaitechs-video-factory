"""SCAITECHS Mailroom on GitHub Actions (replaces the Zapier "Mailroom - Inbox Triage" v3). v1.0, 14 Dec 2026.

Same behaviour as the Zapier workflow: deterministic phone alerts (GitHub failures, YouTube, security/billing),
Gemini classification, labels, auto-replies from jobs@ / sales@ (first message of a thread only), job and
urgent phone alerts, a Calendar pop-up for urgent mail, and archiving of filed non-urgent mail.

Every handled message gets the label SCAITECHS-Triaged, so nothing is processed twice.
PUBLIC REPO: the run log shows counts only, never senders, subjects or content.
Skips cleanly while the Google secrets are missing (see tools/zapier_exit_setup.md).
"""
import base64
import datetime as dt
import email.utils
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from email.mime.text import MIMEText
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gauth import access_token, api  # noqa: E402

GM = "https://gmail.googleapis.com/gmail/v1/users/me"
CAL = "https://www.googleapis.com/calendar/v3/calendars/primary/events"
NTFY = os.environ.get("NTFY_TOPIC", "").strip()
GEMINI_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
MODELS = ["gemini-flash-lite-latest", "gemini-flash-latest"]
# Zapier handled mail up to its last successful run (14 Dec 2026 ~01:30 UTC); start just before that.
SINCE = int(dt.datetime(2026, 12, 14, 1, 0, tzinfo=dt.timezone.utc).timestamp())
MAX_PER_RUN = 40

LABEL_NAMES = {  # Gmail label ids in scaitechs@gmail.com (same ids the Zapier mailroom used)
    "candidates": "Label_41", "sales": "Label_42", "general": "Label_44", "legalAdmin": "Label_46",
    "urgent": "Label_47", "websiteFeedback": "Label_48", "autoReplied": "Label_49",
}
TRIAGED = "SCAITECHS-Triaged"
REPLY_FROM = {"candidate": "jobs@scaitechs.com", "client": "sales@scaitechs.com"}
OWN_DOMAIN = re.compile(r"@scaitechs\.com$", re.I)
NO_REPLY = re.compile(r"(no-?reply|do-?not-?reply|mailer-daemon|postmaster|notification|bounce|alerts?@|newsletter|info@linkedin|youtube\.com|google\.com|microsoft\.com)", re.I)
SEC_PROVIDERS = re.compile(r"@(.*\.)?(google\.com|microsoft\.com|azure\.com|cloudflare\.com|zapier\.com|github\.com|brevo\.com|sendinblue\.com|hostinger\.com|anthropic\.com)$", re.I)
SEC_WORDS = re.compile(r"(new sign-?in|nuovo accesso|password|suspicious|sospett|security alert|unusual|payment (failed|declined)|pagamento non riuscito|billing|invoice overdue|suspend|sospes|account (locked|disabled)|verify your|quota exceeded|expir)", re.I)
APP_GRANT = re.compile(r"(hai consentito all'app|you allowed .* access|granted access)", re.I)
AGENCY = re.compile(r"\b(ir35|day rate|daily rate|interview|vacancy|recruit|colloquio|candidatura|entrevista)\b", re.I)
CATEGORIES = ["candidate", "client", "legal_admin", "general_info", "website_feedback", "job_offer", "automated_other", "spam"]

CLASSIFIER = """You triage incoming email for SCAITECHS LTD, a UK IT consultancy (data analytics, data engineering, solution architecture, EAM/CAFM systems such as IBM Maximo and MRI Evolution, legacy modernisation, training). Its mailbox receives mail sent to scaitechs@gmail.com and to the company addresses info@, sales@, support@, jobs@, legal@, privacy@ and flavio.negri@scaitechs.com.

Classify the email into exactly one category:
- candidate: a person (or their representative) applying for work, sending a CV, or asking to join the SCAITECHS network of consultants and contractors. Mail to jobs@ is usually this.
- client: a potential or existing client asking about SCAITECHS services, a quote, a proposal, a meeting or a project; partnership or subcontracting offers from companies also go here. Mail to sales@ or support@ is usually this.
- legal_admin: contracts, legal notices, invoices, payments, tax, VAT, Companies House, HMRC, banking, insurance, data-protection or privacy requests (including requests to delete data), security or account alerts from providers that need action (Microsoft, Google, Azure, Cloudflare, domain registrars, telecom providers), and any other company administration. Mail to legal@ or privacy@ is usually this.
- general_info: a genuine human asking a general question about the company that is not a job application, a sales enquiry or legal/admin.
- website_feedback: comments, questions or feedback about the scaitechs.com website, its articles, guides, tools or the SCAITECHS videos and YouTube channels; members-area or download questions; YouTube or LinkedIn comment notifications about SCAITECHS content.
- job_offer: a recruiter, agency or employer offering Flavio Negri (or SCAITECHS) a job or contract role, job alerts from job boards, or replies about such roles.
- automated_other: newsletters, marketing, social notifications, receipts and other automated mail that needs no action.
- spam: spam, phishing, scams or suspicious mail.

Urgency: "urgent" only when a real action is needed soon from the company, such as a legal deadline, a contract or payment issue, a security or account problem that could lock the company out, a complaint, a data-protection request with a statutory clock, or a client who explicitly says the matter is urgent or time-critical. Otherwise "normal". Spam is never urgent.
is_automated is "yes" when the sender is a system, a no-reply address, a mailing list or a notification service, otherwise "no".
Extract the sender's first name only if a human signed the email or the display name is clearly a person's name; otherwise "". Summary in English, at most two sentences; urgency_reason one short sentence ("" when normal). Never invent facts.

Answer with JSON only: {"category": one of %s, "urgency": "urgent"|"normal", "urgency_reason": str, "is_automated": "yes"|"no", "sender_first_name": str, "sender_company": str, "language": "en"|"it"|"es"|"fr"|"other", "summary": str}""" % json.dumps(CATEGORIES)

SIGNATURE = "\n".join([
    "SCAITECHS LTD",
    "Data Analytics, Engineering and Solution Architecture",
    "www.scaitechs.com | +44 (0)20 4577 0568",
    "Registered in England and Wales, company number 08532425",
])


def greeting(n):
    n = (n or "").strip()
    return f"Dear {n}," if n else "Hello,"


def candidate_reply(first, has_cv):
    received = ("We have received your message and your CV, and your details are now in our talent pool." if has_cv
                else "We have received your message and your details are now in our talent pool.")
    return "\n".join([
        greeting(first), "", "Thank you for getting in touch with SCAITECHS.", "",
        f"{received} Our team reviews every profile against current and upcoming engagements in the UK and across Europe, and we will contact you directly when a suitable opportunity comes up.",
        "",
        "If you have not told us already, it helps to know your preferred way of working (own limited company, umbrella or employed), your expected day rate or salary, where you are based and whether you are open to remote, hybrid or on-site work. You can simply reply to this email.",
        "",
        "We keep candidate details for up to 24 months and use them for recruitment purposes only. You can ask us to update or delete your data at any time by writing to privacy@scaitechs.com. Our privacy notice is at https://www.scaitechs.com/privacy",
        "", "Kind regards,", "", "Talent Team", SIGNATURE])


def client_reply(first):
    return "\n".join([
        greeting(first), "", "Thank you for contacting SCAITECHS and for your interest in our services.", "",
        "We have received your enquiry and one of our senior consultants will review it and come back to you within a few working days. If your request is time-critical, just reply to this email with the word URGENT in the subject line, or call us on +44 (0)20 4577 0568.",
        "",
        "To help us prepare, it is useful to know a little about the systems involved, the timescales you have in mind and the best time and way to reach you.",
        "", "Kind regards,", "", SIGNATURE])


def uk_ref():
    return "SCX-M-" + dt.datetime.now(ZoneInfo("Europe/London")).strftime("%d%m-%H%M")


def ntfy(title, body, priority, tags, click):
    if not NTFY:
        return
    req = urllib.request.Request("https://ntfy.sh/" + NTFY, data=body[:3000].encode(), method="POST",
                                 headers={"Title": title.encode("ascii", "ignore").decode(), "Priority": priority,
                                          "Tags": tags, "Click": click})
    urllib.request.urlopen(req, timeout=20).read()


def gemini(fields):
    if not GEMINI_KEY:
        raise RuntimeError("no Gemini key")
    prompt = CLASSIFIER + "\n\nEMAIL:\n" + json.dumps(fields, ensure_ascii=False)
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}],
                       "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}).encode()
    last = None
    for model in MODELS:
        for attempt in range(3):
            req = urllib.request.Request(
                f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                data=body, method="POST", headers={"Content-Type": "application/json", "x-goog-api-key": GEMINI_KEY})
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    out = json.load(r)
                txt = out["candidates"][0]["content"]["parts"][0]["text"]
                return json.loads(txt)
            except urllib.error.HTTPError as e:
                last = e.code
                if e.code == 429:
                    break  # quota for this model: try the next model
                time.sleep(4 * (attempt + 1))
            except Exception as e:  # malformed answer: retry
                last = type(e).__name__
                time.sleep(2)
    raise RuntimeError(f"Gemini unavailable ({last})")


def header(msg, name):
    for h in msg.get("payload", {}).get("headers", []):
        if h["name"].lower() == name.lower():
            return h["value"]
    return ""


def plain_body(part):
    if part.get("mimeType") == "text/plain" and part.get("body", {}).get("data"):
        return base64.urlsafe_b64decode(part["body"]["data"] + "==").decode("utf-8", "replace")
    for p in part.get("parts", []) or []:
        t = plain_body(p)
        if t:
            return t
    if part.get("mimeType") == "text/html" and part.get("body", {}).get("data"):
        html = base64.urlsafe_b64decode(part["body"]["data"] + "==").decode("utf-8", "replace")
        return re.sub(r"<[^>]+>", " ", html)
    return ""


def count_attachments(part):
    n = 1 if part.get("filename") else 0
    return n + sum(count_attachments(p) for p in part.get("parts", []) or [])


def label_ids(tok):
    labels = api(tok, "GET", GM + "/labels").get("labels", [])
    by_name = {l["name"]: l["id"] for l in labels}
    if TRIAGED not in by_name:
        by_name[TRIAGED] = api(tok, "POST", GM + "/labels", {"name": TRIAGED, "labelListVisibility": "labelHide",
                                                              "messageListVisibility": "hide"})["id"]
    return by_name


def send_reply(tok, msg, to_addr, from_addr, from_name, text):
    subj = header(msg, "Subject")
    m = MIMEText(text, "plain", "utf-8")
    m["To"] = to_addr
    m["From"] = email.utils.formataddr((from_name, from_addr))
    m["Reply-To"] = from_addr
    m["Subject"] = subj if subj.lower().startswith("re:") else "Re: " + subj
    mid = header(msg, "Message-ID")
    if mid:
        m["In-Reply-To"] = mid
        m["References"] = (header(msg, "References") + " " + mid).strip()
    raw = base64.urlsafe_b64encode(m.as_bytes()).decode()
    api(tok, "POST", GM + "/messages/send", {"raw": raw, "threadId": msg["threadId"]})


def handle(tok, labels, mid, stats):
    msg = api(tok, "GET", f"{GM}/messages/{mid}", params={"format": "full"})
    triaged = labels[TRIAGED]
    done = lambda add=(), remove=(): api(tok, "POST", f"{GM}/messages/{mid}/modify",  # noqa: E731
                                          {"addLabelIds": [triaged, *add], "removeLabelIds": list(remove)})
    name, from_email = email.utils.parseaddr(header(msg, "From"))
    from_email = from_email.lower()
    reply_to = email.utils.parseaddr(header(msg, "Reply-To"))[1] or from_email
    if from_email == "scaitechs@gmail.com" or OWN_DOMAIN.search(from_email):
        done(); stats["own"] += 1; return
    to_list = [a.lower() for _, a in email.utils.getaddresses([header(msg, "To"), header(msg, "Cc")]) if a]
    subject = header(msg, "Subject")
    body = plain_body(msg.get("payload", {}))[:8000]
    attachments = count_attachments(msg.get("payload", {}))
    link = f"https://mail.google.com/mail/?authuser=scaitechs@gmail.com#all/{msg['threadId']}"

    rule = None
    if from_email == "notifications@github.com" and re.search(r"run failed|failed:", subject, re.I):
        repo = (re.search(r"\[([^\]]+)\]", subject) or [None, "GitHub"])[1].replace("scaitechs-ltd/", "")
        rule = ("GitHub run failed: " + repo, subject[:200] + "\nThe pipeline retries on its own; act if this repeats.", "default", "x")
    elif re.search("youtube", from_email + " " + subject, re.I):
        lim = re.search(r"(limit|limite|quota)", subject + " " + body[:2000], re.I)
        rule = (("YouTube limit reached: " if lim else "YouTube: ") + subject[:80],
                "From " + from_email + ("\nUploads must pause until the limit resets (about 24 hours)." if lim else ""),
                "high" if lim else "default", "tv")
    elif SEC_PROVIDERS.search(from_email) and SEC_WORDS.search(subject) and not APP_GRANT.search(subject + " " + body[:500]):
        rule = ("Security/billing: " + subject[:80], "From " + from_email +
                "\nCheck it on your phone; never enter passwords or card details in a shared browser.", "urgent", "lock")
    if rule:
        ref = uk_ref()
        ntfy(rule[0] + " " + ref, rule[1] + "\n\nRef " + ref, rule[2], rule[3], link)
        done(); stats["rule_alert"] += 1; return

    ai = gemini({"from_name": name, "from_email": from_email, "to_and_cc": ", ".join(to_list), "subject": subject,
                 "attachment_count": str(attachments), "body": body})
    s = lambda k: ai.get(k) if isinstance(ai.get(k), str) else ""  # noqa: E731
    category = s("category") if s("category") in CATEGORIES else "automated_other"
    sent_to = lambda a: a in to_list  # noqa: E731
    privacy = sent_to("privacy@scaitechs.com")
    if category != "spam":
        if sent_to("legal@scaitechs.com") or privacy:
            category = "legal_admin"
        elif sent_to("jobs@scaitechs.com") and category == "general_info":
            category = "candidate"
        elif (sent_to("sales@scaitechs.com") or sent_to("support@scaitechs.com")) and category == "general_info":
            category = "client"
    urgent = (s("urgency") == "urgent" or privacy) and category != "spam"
    reason = s("urgency_reason") or ("Sent to privacy@ - possible data-protection request with a statutory deadline." if privacy else "")
    automated = s("is_automated") == "yes" or bool(NO_REPLY.search(from_email))
    first, summary = s("sender_first_name"), s("summary")
    stats["cat_" + category] = stats.get("cat_" + category, 0) + 1

    job_like = category == "job_offer" or (not automated and category not in ("spam", "candidate") and AGENCY.search(subject))
    if job_like or urgent:
        dom = from_email.split("@")[-1]
        ref = uk_ref()
        ntfy(("URGENT mail from " if urgent and not job_like else "New job email from ") + dom + " " + ref,
             ((reason or summary)[:300] if urgent and not job_like else "Open Gmail to read it (job details are not sent to the phone).") + "\n\nRef " + ref,
             "urgent" if urgent else "high", "rotating_light" if urgent else "briefcase", link)
        stats["phone_alert"] += 1

    if category in ("job_offer", "automated_other", "spam") and not urgent:
        done(); return  # left to the existing Gmail filters, as before

    want = {"candidate": "candidates", "client": "sales", "legal_admin": "legalAdmin", "general_info": "general",
            "website_feedback": "websiteFeedback"}.get(category)
    add = [LABEL_NAMES[want]] if want else []
    if urgent:
        add.append(LABEL_NAMES["urgent"])
    first_in_thread = msg["threadId"] == msg["id"]
    text = candidate_reply(first, attachments > 0) if category == "candidate" else client_reply(first) if category == "client" else ""
    reply = bool(text) and category in REPLY_FROM and not automated and first_in_thread and bool(from_email)
    if reply:
        send_reply(tok, msg, reply_to, REPLY_FROM[category],
                   "SCAITECHS LTD Talent Team" if category == "candidate" else "SCAITECHS LTD", text)
        add.append(LABEL_NAMES["autoReplied"])
        stats["auto_replied"] += 1

    if urgent:
        start = dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=2)
        api(tok, "POST", CAL, {
            "summary": "URGENT mail: " + (subject[:80] or "(no subject)"),
            "description": f"From: {name} <{from_email}>\nCategory: {category}\nWhy urgent: {reason}\nSummary: {summary}\n\nOpen: {link}",
            "start": {"dateTime": start.isoformat()}, "end": {"dateTime": (start + dt.timedelta(minutes=15)).isoformat()},
            "reminders": {"useDefault": False, "overrides": [{"method": "popup", "minutes": 1}]},
            "visibility": "private", "transparency": "transparent"})
        done(add)
    else:
        done(add, ["INBOX"])  # archive filed mail
    stats["filed"] += 1


def main():
    try:
        tok = access_token("gmail")
    except Exception as e:
        print(f"::warning::Google sign-in failed ({type(e).__name__}); the refresh token may need renewing.")
        ntfy("Mailroom: Google sign-in failed", "The mailroom could not sign in to scaitechs@gmail.com. Renew GMAIL_REFRESH_TOKEN (tools/zapier_exit_setup.md).", "high", "warning", "https://github.com/scaitechs-ltd/scaitechs-video-factory/actions")
        return 1
    if not tok:
        print("::notice::Google secrets not set yet: mailroom idle (see tools/zapier_exit_setup.md).")
        return 0
    try:
        labels = label_ids(tok)
    except RuntimeError as e:
        if "HTTP 403" in str(e):  # token exists but was not granted Gmail (or the Gmail API is not enabled yet)
            print("::notice::Google token has no Gmail permission yet: mailroom idle (tools/zapier_exit_setup.md, part A).")
            return 0
        raise
    q = f"in:inbox -in:chats -from:scaitechs@gmail.com -label:{TRIAGED} -label:SCAITECHS-Auto-Replied after:{SINCE}"
    ids = [m["id"] for m in api(tok, "GET", GM + "/messages", params={"q": q, "maxResults": MAX_PER_RUN}).get("messages", [])]
    stats = {"seen": len(ids), "own": 0, "rule_alert": 0, "phone_alert": 0, "auto_replied": 0, "filed": 0, "deferred": 0}
    for mid in reversed(ids):  # oldest first
        try:
            handle(tok, labels, mid, stats)
        except Exception as e:  # leave it untriaged; the next run retries it
            stats["deferred"] += 1
            print(f"deferred one message: {type(e).__name__}: {str(e)[:120]}")
    print(json.dumps(stats))  # counts only: public log
    return 0


if __name__ == "__main__":
    sys.exit(main())
