---
title: Automated Decisions: What the New UK Guidance Means for System Design
lead: A score, a filter or a rule can decide something important about a person before anybody looks. The UK regulator published its final guidance on this in December 2026. This article turns it into plain design questions for the people who build, configure and support systems.
theme: other
updated: 24 December 2026
photo: plant
---
## What Is New, and Since When

**Automated decision-making** means that a system decides something about a person, and no human takes a real part. It can be modern AI or a simple score in an older program.

Two things are new in the United Kingdom:

- **The law, in force.** Section 80 of the Data (Use and Access) Act 2025 put four new articles, 22A to 22D, into the UK GDPR. They have applied in full since 5 February 2026.
- **The guidance, final.** The UK regulator published its guidance on these articles on 9 December 2026. On 30 September 2026 the Information Commission took over from the Information Commissioner's Office (ICO). Its guidance is still on the ICO website, so this article says ICO. A draft came out in March 2026, so check the date of the page that you read.

A third step is still to come: a code of practice on AI and automated decisions. Regulations in force since 12 May 2026 tell the Information Commissioner to prepare it, without a deadline. The law firm Lewis Silkin reports a consultation in spring 2027 and a final code in the first half of 2028. We did not find these dates on the ICO pages that we read, so they may change.

We read the sources on 23 December 2026. This article covers the general rules, not police or intelligence work.

## Three Questions Show Whether the Rules Apply

The guidance looks for three things together. If one is missing, these special rules do not apply. The rest of data protection law still does.

:::fig steps
{"title":"Three Questions for Every Screen That Decides","alt":"Three questions in order. First: does the system make a decision about a person? Second: is the decision significant, for example for money, work, housing or health? Third: is there no meaningful human involvement? Three times yes means that Articles 22A to 22D of the UK GDPR apply. The third question is highlighted, because it depends most on design.","items":[["user-cog","Does the system decide about a person?"],["scale","Is the effect legal or similarly serious?"],["users","Is there no meaningful human part?"]],"hot":2,"hotlabel":"Design decides this one","cols":3,"note":"Simplified from the ICO guidance, 9 December 2026."}
:::

“Significant” means a legal effect, or an effect of similar weight. The ICO names areas such as finances, employment, health, education, housing and essential services. It also says that you should think of the person concerned, not only of the system in general. A positive result can be significant too, so automatic approvals need the same three questions.

A tool that turns a person's data into an insurance risk score, and sets the price from it with no real human part, is covered. A tool that writes a summary of a meeting is not likely to be. Both examples are from the guidance.

## A Click on Approve Is Not a Decision

Many systems already have an approval button. The guidance asks what happens behind it.

:::fig columns
{"title":"Real Review or Only a Rubber Stamp?","alt":"Two columns. Signs of real review: it happens before the decision is applied, the reviewer sees the relevant data, has the time and training, and may change the result. Signs of a rubber stamp: only samples are checked, the result is accepted by routine, the reviewer sees only a score, or changing the result is not realistic.","bg":"navy","cols":[{"title":"Signs of real review","icon":"circle-check","color":"green","fit":"For each decision","points":[["y","Before the result is applied"],["y","The relevant data is on screen"],["y","Time, training and authority"],["y","The result can really change"]]},{"title":"Signs of a rubber stamp","icon":"circle-x","color":"coral","fit":"Looks human, is not","points":[["n","Only samples are checked"],["n","Accepted by routine"],["n","Only a score is visible"],["n","No realistic way to say no"]]}]}
:::

Checking a sample is still useful for quality. In the ICO's view, it does not turn the unchecked decisions into human ones. The same is true for the people who designed the system.

So a target such as “200 approvals in an hour” is also a design problem.

## Look at the First Filter, Not Only the Last Step

A process can end with a careful person and still contain an automated decision near the start. The guidance says that the whole process should be assessed, and that later human work does not always repair an earlier automated step.

:::fig chain
{"title":"Invented Example: A Job Portal for IT Support Staff","alt":"Four steps in an invented recruitment process. The applicant sends a form. The system gives a score and removes everybody below 60. A manager interviews the people who are left. The manager chooses one person. The second step is highlighted, because people are rejected there and nobody has looked. Good: low scores go to a trained person first. Bad: the manager never learns who was removed.","items":[["file-text","Applicant","Sends the form"],["filter","System","Removes scores below 60"],["users","Manager","Meets the rest"],["check","Manager","Chooses one person"]],"key":1,"good":"A trained person looks at low scores before any rejection","bad":"The manager never learns who was removed"}
:::

Ask of every filter, ranking and threshold: **who disappears here, and does anybody know?**

## Turn the Four Safeguards Into Functions

If the three answers are yes, Article 22C requires safeguards. There are four, and each one becomes something that a team can design and test. One single process may cover them all.

:::fig matrix
{"title":"From Safeguard to System Function","alt":"Four safeguards with their meaning and a possible function. Information: tell the person about the decision, the reasons and their options; a clear message with the main reasons. Representation: the person can give their view; a reply form with attachments. Human intervention: a person can really change the result; a review queue with full data and an override. Contestation: the person can challenge the result; a case with an owner and a due date.","heads":["What the person gets","What you could build"],"rows":[{"icon":"mail","label":"Information","color":"blue","cells":["The decision, the reasons, the options","A clear message with the main reasons"]},{"icon":"message-circle","label":"Their view","color":"teal","cells":["A way to add facts","A reply form with attachments"]},{"icon":"user-cog","label":"Human help","color":"purple","cells":["Somebody who can change the result","A review queue with an override"]},{"icon":"flag","label":"Challenge","color":"coral","cells":["A way to contest","A case with an owner and a date"]}],"bg":"ice","note":"Left: from the ICO guidance. Right: our design ideas."}
:::

The guidance adds details that belong in a specification:

- **The message is active.** The person should not have to ask whether a system decided. The information comes after each such decision, in addition to the general privacy notice.
- **The clock is short.** A request is answered without undue delay, and within one month at the latest. Complex or repeated requests can take two months more, if the person is told in the first month.
- **Secrets have limits.** A company may protect trade secrets and fraud rules. The person must still learn enough to decide what to do next.
- **Time matters.** Some results are hard to reverse. The guidance asks you to plan for this. A short delay before the effect is our own suggestion.

## Keep Enough to Explain One Decision Later

The guidance recommends systems that can rebuild a decision, for example with an audit trail. For IT people, that is a question about tables and logs. The list below is our own suggestion.

| Store | Why |
|---|---|
| **Date, time and case number** | To find the decision again |
| **Input values used** | The master data may change tomorrow |
| **Model or rule version, and the threshold** | To know which logic was active |
| **Score and main reasons** | To write a clear explanation |
| **What the reviewer saw and chose** | To show a real human part |
| **Changed or not, and why** | To see whether people ever disagree |

The last line gives you a useful number. If the reviewers never change a result, ask why. The system may be excellent, or nobody may be looking.

:::warn
**A decision log is full of personal data.** Keep only what you need, limit who can read it, set a deletion date, and never copy it into a test database without a clear reason and protection.
:::

## Check the Data Before You Check the Model

Some data has stricter limits. **Special category data** includes health, ethnic origin, religion and trade union membership. Under Article 22B, a significant decision that uses it, even in part, cannot normally be fully automated. There are narrow exceptions, such as explicit consent. The others need a contract with the person or a basis in law, and in both cases a substantial public interest condition.

The new legal ground called “recognised legitimate interest” cannot support these decisions. Ask your data protection lead to confirm the legal ground before the build starts. Ask also about a data protection impact assessment (DPIA), a written check of the risks to people. The ICO says that it is a must where a high risk is likely.

A free text field deserves special care. Somebody can write “I was in hospital” in a comment box, and the model will read it.

## One Good Example and One Bad One

:::case
{"title":"The Good One: Low Scores Get Eyes","what":"A team planned a portal that scores requests for a payment plan. Requests with a low score were to be refused at once.","why":"The effect on a person's money can be serious, and nobody would have looked before the refusal.","fix":"Low scores went to a trained reviewer with the full request and the right to change the result. Automatic approvals were checked against the same three questions. The reason was stored, and the letter explained how to disagree."}
:::

:::case
{"title":"The Bad One: Approve All","what":"A second team added a human step to a similar portal. The list had one button, \"Approve all\", and showed only names and scores.","why":"The team wanted to show that a person was involved. The reviewer had 300 cases a day and no training.","fix":"The button was removed. Each case opened with its data and reasons, the daily number was cut, and the team counted how often a reviewer disagreed."}
:::

## Outside the UK, Other Rules Apply

This article describes UK law only. The European Union has its own GDPR and its AI Act, with other conditions and dates. Many other countries have rules of their own. Do not copy a UK design to another country without a new check. The guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world) gives an overview.

This is general information, not legal advice. A real case needs your data protection lead or a qualified lawyer.

:::checklist
{"title":"Start with one system this week","items":[["scan-search","List every score, filter and threshold about people"],["filter","Mark where a person can be refused with no review"],["clock","Measure how long a reviewer really has"],["database","Try to rebuild one decision from last month"],["mail","Read the message that the person receives"],["shield-check","Show the result to your data protection lead"]]}
:::

## Sources

- [UK legislation, Data (Use and Access) Act 2025, section 80, in full force since 5 February 2026](https://www.legislation.gov.uk/ukpga/2025/18/section/80)
- [UK legislation, SI 2026/425, code of practice on AI and automated decisions, in force since 12 May 2026](https://www.legislation.gov.uk/uksi/2026/425/made)
- [ICO, automated decision-making, including profiling, final guidance, 9 December 2026](https://cy.ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/automated-decision-making/)
- [ICO, what is ADM, 9 December 2026](https://cy.ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/automated-decision-making/what-is-adm/)
- [ICO, what the UK GDPR says about ADM, 9 December 2026](https://cy.ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/automated-decision-making/what-does-the-uk-gdpr-say-about-adm/)
- [ICO, how to carry out ADM lawfully, 9 December 2026](https://cy.ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/automated-decision-making/how-do-we-carry-out-adm-lawfully/)
- [ICO, the ADM safeguards, 9 December 2026](https://cy.ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/automated-decision-making/what-are-the-adm-safeguards/)
- [Lewis Silkin, the ICO's final guidance and the planned code of practice, 17 December 2026](https://www.lewissilkin.com/insights/2026/12/17/automated-decision-making-under-the-uk-gdpr-icos-final-guidance-102of3y)
- [Burges Salmon, what changed in the final guidance, December 2026](https://www.burges-salmon.com/articles/102oefe/ico-finalises-its-automated-decision-making-guidance-what-has-changed-and-what)
- [GOV.UK, Information Commission succeeds the ICO, 30 September 2026](https://www.gov.uk/government/news/information-commission-succeeds-the-ico-as-uks-data-protection-regulator)
