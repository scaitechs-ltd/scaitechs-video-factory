# SCAITECHS video pipeline

Code and published content records for SCAITECHS LTD videos (https://www.scaitechs.com/videos).

All content and code is (c) SCAITECHS LTD. All rights reserved. No licence is granted to copy, modify, reuse or
redistribute any part of it. General information only, not professional advice.

## Research sweep (autonomous, outside Claude)

Keeps every Academy topic improving with grounded web research. Runs on GitHub Actions, not in Claude.

- **What:** `tools/research_sweep.py`, started by `.github/workflows/research_sweep.yml`. Topics come from
  `data/research_topics.json` (77 topics: MAS92 Ep00-10, Integration, EVOM, EVO, SUP, AI92, new-topic guides, BSAD;
  rebuild it with `python3 tools/research_topics_build.py` when episodes are added). For each topic one Gemini call
  with Google Search grounding asks what is new or changed (versions, end-of-support dates, regulations), practitioner
  pitfalls from forums and communities, the strongest competitor videos/articles and their gap, concrete facts with
  source URL and date, and additions or corrections to our current script (compared with the script in this repo).
- **Cadence:** daily at 03:17 UTC, about 11 topics per run, so every topic is refreshed about once a week. Can also be
  started by hand (Actions > Research sweep > Run workflow), for chosen topic ids or as a dry run.
- **Where results go:** branch `research-data` only (never main): `research/<topic>/<date>.md` dossiers,
  `research/INDEX.md` (new HIGH/MED "changes that matter" of the last 7 days first, then every topic) and
  `research/state.json` (rotation, findings already seen, cost meter). A finding seen once is never flagged as new again.
- **Cost:** Gemini paid tier. The model is the best one on the account whose projected month fits under 80 % of the
  repository variable `RESEARCH_MONTHLY_CAP_USD` (default 10 USD, about GBP 7.50). With the defaults that is
  `gemini-2.5-flash`: about 0.02 USD a topic, grounding inside the 1,500 free grounded prompts a day, so roughly
  3-6 USD a month. Hard stops: the monthly cap (checked before each call), `RESEARCH_RUN_TOKEN_CAP` (250,000 tokens a
  run) and a per-call output limit. `RESEARCH_MODEL` forces one model; a Pro model needs a cap of about 30 USD.
- **Second engine (optional, paid):** a Perplexity Sonar step runs only when the secret `PERPLEXITY_API_KEY` exists
  (capped by `PERPLEXITY_MONTHLY_CAP_USD`, default 5 USD; about 0.02 USD a topic with `sonar`). Without the secret the
  step shows as skipped. No account or key is created by this pipeline.
- **Public repository:** dossiers hold public-source research and our own suggestions only. Every line passes the
  `REVIEW_DENY_TERMS` deny list (same secret as the review pipeline) plus an e-mail/phone filter; a matching line is
  replaced by a "withheld" marker and the logs show only the count.
- **Alerts:** one ntfy line (secret `NTFY_TOPIC`) when a run finds new HIGH findings, delivered at 07:05 London time.
- **How findings flow back:** a weekly Claude review reads `research/INDEX.md` on `research-data`, checks each new
  HIGH (and worthwhile MED) finding against its source, and turns the confirmed ones into content pull requests
  (script, article or description changes) through the normal review gates. Nothing in a dossier is published as-is.
- **Test without spending:** `python3 tools/research_sweep.py --out /tmp/research --dry-run` (no network, fake answers).
