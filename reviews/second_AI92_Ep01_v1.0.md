# Second review: AI92_Ep01_v1.0

Reviewed 2026-12-13T17:59:29Z by second_review v1.1. Gate: **FIX**.

## AI second opinion (gemma-4-31b-it): NOT_GREEN

The script is technically detailed, maintains a professional human tone, and adheres to all confidentiality and claim restrictions. Two specific technical details regarding support deadlines and the MCP server require verification against 2026 vendor documentation.

- MEDIUM | 1 | "ends on 30 April 2027" | Specific support end date for Maximo 7.6.1 under MAS license | Fix: verify against the vendor documentation
- MEDIUM | 1 | "Maximo MCP server" | Use of "MCP" (Model Context Protocol) as a specific architectural bridge | Fix: verify against the vendor documentation

## Lint script.md (content_lint v1.0): NOT_GREEN

- MEDIUM | product_name | line 12: | 02 | The Assistant Before 9.2 | 1:16 | 0:44 | 2 | The Maximo AI assis | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- MEDIUM | product_name | line 13: | 03 | What Is New in 9.2 | 2:01 | 1:13 | 2 | In its article on Maximo  | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- MEDIUM | product_name | line 13: | 03 | What Is New in 9.2 | 2:01 | 1:13 | 2 | In its article on Maximo  | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- MEDIUM | product_name | line 15: | 05 | How the Pieces Fit Together | 3:44 | 1:01 | 3 | It helps to sepa | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- LOW | plain_english | "| # | Section | Start | Length..." | 7 sentence(s) over 35 words | Fix: split them
- LOW | captions | script table | 4 narration sentence(s) over 200 characters | Fix: shorter sentences caption better

*Internal review record. SCAITECHS LTD.*

## Checked by autopilot 2026-12-14T08:15Z: CLEARED

Facts verified: MAS dual support for Maximo 7.6.1.x ends 30 April 2027 (public sources); Maximo MCP server ships with MAS 9.2. Lint 'bare 9.2' hits are section titles in a series about MAS 9.2: style only. Sources: IBM 'Introducing Maximo Application Suite 9.2' (ibm.com/new/announcements); MAS 9.2 GA 25 June 2026; IBM shipped a Maximo MCP server with MAS 9.2 (IBM Community blog, 13 Jul 2026).
