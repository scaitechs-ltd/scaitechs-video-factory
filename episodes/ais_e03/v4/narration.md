# Automated Decisions: What the New UK Guidance Means for System Design: narration

Presenter: Mei (AI-generated presenter, labelled on screen).

## Part 1 (475 words)

**MEI:** A job portal can reject somebody before any human has seen the form. In our invented example, the system removes every applicant with a score below 60. A manager then interviews the rest, and never learns who disappeared.

I'm Mei, an AI-generated presenter. Here are four design checks for systems that decide about people, based on UK rules.

The rules are Articles 22A to 22D of the UK GDPR. As we read it in December 2026, they have applied in full since 5 February 2026. The UK regulator published its final guidance on 9 December 2026. The rules can cover modern AI, or a simple score in an older program.

First, ask three questions about the decision. Does the system decide about a person? Is the effect legal, or similarly serious, for example for money, work, housing or health? Is there no meaningful human part? Three times yes means that these special rules apply. If one is missing, they don't, but the rest of data protection law still applies.

Automatic approvals need the same three questions, because a positive result can be significant too.

Second, look behind the approve button. In a real review, a person sees the relevant data before the result is applied. That person has time, training and authority, and can really change the result. Two hundred approvals in an hour is a design problem, not a talent. Checking only samples helps quality. In the regulator's view, it doesn't make the unchecked decisions human.

Third, look at the first filter, not only the last step. Later human work does not always repair an earlier automated step. Ask of every filter: who disappears here, and does anybody know?

Fourth, turn the four legal safeguards into functions. Tell the person about the decision, the main reasons and the options. Give them a way to add their view. Give them a human who can really change the result. And give them a way to challenge it.

The person shouldn't have to ask whether a system decided. A request is answered without undue delay, and within one month at the latest. Complex or repeated requests can take two months more, if the person is told in the first month.

Sensitive data, such as health data, has stricter limits. A significant decision that uses it, even in part, cannot normally be fully automated. The exceptions are narrow, so ask your data protection lead before the build starts.

This week, try to rebuild one decision from last month. You'd want the input, the rule version, the score, and what the reviewer chose. If your reviewers never change a result, ask why. The system may be excellent, or nobody may be looking.

This is general information, not legal advice. Rules and products change, so check the current official page. The sources are in the article on the SCAITECHS website.
