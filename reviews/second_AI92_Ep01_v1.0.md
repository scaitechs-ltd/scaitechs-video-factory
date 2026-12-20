# Second review: AI92_Ep01_v1.0

Reviewed 2026-12-20T13:47:41Z by second_review v1.1. Gate: **FIX**.

## AI second opinion (gemma-4-31b-it): NOT_GREEN

The script is well-written, maintains a professional human tone, and adheres to confidentiality and claim restrictions. Several specific technical details regarding version numbers, release dates, and architectural components must be verified against 2026 vendor documentation.

- MEDIUM | 1 | "released by IBM on 25 June 2026" | Specific release date not verifiable in current training data | Fix: verify against the vendor documentation
- MEDIUM | 1 | "dual support... ends on 30 April 2027" | Specific support end date not verifiable in current training data | Fix: verify against the vendor documentation
- MEDIUM | 1 | "through the Maximo MCP server" | Specific architectural component name not verifiable in current training data | Fix: verify against the vendor documentation
- MEDIUM | 1 | "Maximo AI Service is the platform service" | Specific platform service name not verifiable in current training data | Fix: verify against the vendor documentation
- MEDIUM | 1 | "Red Hat OpenShift 4.16 or later" | Specific version prerequisite not verifiable in current training data | Fix: verify against the vendor documentation

## Lint script.md (content_lint v1.0): NOT_GREEN

- MEDIUM | product_name | line 12: | 02 | The Assistant Before 9.2 | 1:16 | 0:44 | 2 | The Maximo AI assis | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- MEDIUM | product_name | line 13: | 03 | What Is New in 9.2 | 2:01 | 1:13 | 2 | In its article on Maximo  | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- MEDIUM | product_name | line 13: | 03 | What Is New in 9.2 | 2:01 | 1:13 | 2 | In its article on Maximo  | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- MEDIUM | product_name | line 15: | 05 | How the Pieces Fit Together | 3:44 | 1:01 | 3 | It helps to sepa | bare "9.2" | Fix: put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"
- LOW | plain_english | "| # | Section | Start | Length..." | 7 sentence(s) over 35 words | Fix: split them
- LOW | captions | script table | 4 narration sentence(s) over 200 characters | Fix: shorter sentences caption better

*Internal review record. SCAITECHS LTD.*
