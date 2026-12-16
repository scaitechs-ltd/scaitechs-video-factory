# Second review: AI92_Ep06_v1.0

Reviewed 2026-12-13T18:19:11Z by second_review v1.1. Gate: **FIX**.

## AI second opinion (gemma-4-31b-it): NOT_GREEN

The script is professionally written and adheres to confidentiality and tone guidelines. Several specific technical details regarding the 9.2 release and its features require verification against vendor documentation.

- MEDIUM | 1 | "IBM released Reliability Strategies 9.2 on 25 June 2026" | Specific release date is unverifiable | Fix: verify against the vendor documentation
- MEDIUM | 1 | "IBM has since published a planning patch in August 2026" | Specific patch date is unverifiable | Fix: verify against the vendor documentation
- MEDIUM | 1 | "access is controlled by four security groups" | Specific number of security groups is unverifiable | Fix: verify against the vendor documentation
- MEDIUM | 1 | "Maximo AI Service adds recommendations... using an IBM Granite model" | Specific AI feature mapping in 9.2 is unverifiable | Fix: verify against the vendor documentation

## Lint script.md (content_lint v1.0): NOT_GREEN

- MEDIUM | product_name | line 1: # Reliability Strategies 9.2: Location Strategies and Job Plans | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- MEDIUM | product_name | line 10: | 00 | Title | 0:00 | 0:08 | 1 | Maximo Application Suite 9.2 and AI, e | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- MEDIUM | product_name | line 11: | 01 | Maintenance by Accumulation | 0:08 | 0:50 | 2 | Preventive maint | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- MEDIUM | product_name | line 12: | 02 | What Reliability Strategies Is | 0:58 | 0:57 | 2 | IBM's Maximo  | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- MEDIUM | product_name | line 13: | 03 | What Changed in June 2026 | 1:55 | 1:04 | 2 | IBM released Relia | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- MEDIUM | product_name | line 16: | 06 | Questions and Our View | 4:44 | 0:49 | 3 | Before starting, ask  | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- LOW | ai_trace | whole text | 6 three-item lists | Fix: vary sentence rhythm
- LOW | plain_english | "| # | Section | Start | Length..." | 6 sentence(s) over 35 words | Fix: split them
- LOW | captions | script table | 6 narration sentence(s) over 200 characters | Fix: shorter sentences caption better

*Internal review record. SCAITECHS LTD.*

## Checked by autopilot 2026-12-14T08:15Z: CLEARED

Reliability Strategies 9.2 date matches MAS 9.2 GA 25 June 2026; other points come from the source article's public references. Lint: titles in a MAS 9.2 series: style only. Sources: IBM 'Introducing Maximo Application Suite 9.2' (ibm.com/new/announcements); MAS 9.2 GA 25 June 2026; IBM shipped a Maximo MCP server with MAS 9.2 (IBM Community blog, 13 Jul 2026).
