---
title: 2,539 Secrets on GitHub: When the Assistant Writes Them Down
lead: You approve a command once and choose "don't ask again". The AI assistant saves the command, and if there is a password inside, it goes into a file too. In November 2026, two security vendors reported how many secrets had become public in this and similar ways. This article explains the numbers, their limits and a calm way to check your own projects.
theme: other
updated: 24 December 2026
photo: network
---
## What Happened, With Dates

A **secret** is a password, an access key or a similar code that opens a system. **GitHub** is a website where developers store and share code, often in public. A **repository** is one project there.

On 5 November 2026, the security vendor Apiiro published a study about Claude Code, an AI coding assistant made by Anthropic. The assistant asks before it runs a command. If the user answers "Yes, and don't ask again", it saves the approved command in a settings file inside the project. If the command holds a password, the password is saved too.

:::fig chain
{"title":"How a Password Reaches a Public Page","alt":"Four boxes in a row, simplified. A command contains a password. The user approves it and chooses do not ask again. The assistant saves the whole command in a settings file. The file is uploaded with the project and becomes public. The third box is highlighted, because the secret is written down there without a clear sign. Good: the command holds only the name of a secret. Bad: the password is typed into the command.","items":[["terminal","Command","It holds a password"],["circle-check","Approval","\"Don't ask again\""],["file-code","File","The full command is saved"],["upload","Public","The file goes online"]],"key":2,"good":"The command holds only the secret's name","bad":"The password is typed into the command","note":"Simplified from the vendors' reports."}
:::

The user wanted fewer questions. The saved password is a side effect that is easy to miss.

## What the Number Counts

The number in the title needs a careful reading. It comes from a **vendor study**: Apiiro sells security products.

The first search looked at 104,185 public copies of the personal settings file. About one in a hundred, 1,122 files, held what the researchers counted as real secrets. Together they held 1,379 different ones, among them 379 database passwords.

Then the researchers searched more widely: older versions of the files, settings files that teams share on purpose, and saved conversations with the assistant. The total became **2,539 different secrets in 1,994 repositories**.

Four days later, on 9 November, GitGuardian, which also sells security products, published its own count. It is much higher, because it counts something else.

:::fig matrix
{"title":"Two Vendor Studies, Two Ways to Count","alt":"A table that compares two vendor studies of November 2026. Apiiro found 2,539 different secrets in 1,994 repositories; it counted current files, older versions, shared settings and saved conversations; it did not test if the secrets still worked. GitGuardian found 31,088 different secrets in 23,276 repositories; it counted every version uploaded since January 2025, for the personal settings file only; an automatic check found that 5,343 worked when they were detected.","heads":["Apiiro","GitGuardian"],"rows":[{"icon":"key","label":"Different secrets","color":"coral","cells":["2,539","31,088"]},{"icon":"git-branch","label":"Repositories","color":"blue","cells":["1,994","23,276"]},{"icon":"search","label":"What was counted","color":"purple","cells":["Several file types and older versions","One file type, every uploaded version"]},{"icon":"circle-check","label":"Did they still work?","color":"teal","cells":["Not tested","5,343 worked when found"]}],"note":"Both are vendor studies, November 2026. Do not add the numbers."}
:::

## What Is Known and What Is Not

**Not proof of an attack.** The studies count secrets that were visible. They do not say how many were misused, and they do not describe a break-in at GitHub.

**Not proof that the assistant uploaded them.** In 539 of 1,105 repositories, Claude Code had worked on a change to the settings file. The study says that this does not show who published the secret.

**A partial protection existed.** Anthropic's documentation says that the assistant keeps the personal file out of Git, the version control tool, when it creates the file. But this rule sits on one developer's computer. It does not travel to a colleague's copy.

**The trend is falling, and the vendor is not sure why.** GitGuardian counted far fewer cases in autumn:

:::fig bars
{"title":"Secrets Seen in New Uploads, by Month in 2026","alt":"Four bars for 2026, counted by the vendor GitGuardian in the personal settings file of Claude Code. April: 12,535 occurrences, the highest month. June: 5,276. August: 1,916. October: 959. The vendor does not know the reason for the fall.","items":[["April",12535,"12,535",true],["June",5276,"5,276"],["August",1916,"1,916"],["October",959,"959"]],"why":"The vendor lists possible reasons, but no proof","note":"Four selected months. Occurrences, not different secrets. Source: GitGuardian (vendor), 9 Nov 2026."}
:::

**A change is reported.** Anthropic's reply in the press was that the product had not removed secrets from saved approvals in the past, and that the team was working on options.

Then the product changed. Anthropic's change list for version 2.1.323, dated 12 November 2026, says that an approval that looks like it holds a secret now lasts for one session and is not saved. The same is true if Git already tracks the personal file. The list does not say how a secret is recognised, so some may still be missed. Check your version. Files saved before the update still need a check.

## Why It Matters for IT People

**The problem is wider than one product.** GitGuardian looked at the settings files of 30 AI agents and found secrets in all of these file types. An assistant remembers things in settings, logs and notes. Each of them is a new place to check.

**A search tool may miss it.** Two well-known free scanners together missed about one in five of the affected files in the Apiiro study. A password in the middle of a command does not always look like a key.

**Code is not the only way out.** The same file was also found inside published container images. A container image is a package that holds a program and everything it needs. Deleting the file from the code does not change an image that is already public.

:::case
{"title":"The Report Script and the Saved Approval","what":"A report developer asked an AI assistant to test a database query. The command held the password of the reporting account. He was asked five times, so he chose \"don't ask again\".","why":"The approval, with the password, went into a file in the project folder. A month later, the team shared that folder with a supplier.","fix":"A colleague noticed the file in a review. They changed the password first, checked the logs, removed the file and asked the supplier to delete its copy. Now the command reads the password from the company's password store, and the assistant sees only its name."}
:::

## A Good Way: Change the Secret First

It is tempting to delete the file and feel safe. But old versions stay in the history of the project, and other people may have copies. GitHub's own guide puts the cleaning late, after the secret has been made useless.

:::fig steps
{"title":"If You Find a Secret","alt":"Five steps in order. Revoke: make the old secret useless and create a new one. Update: give the new secret to the services that need it. Check: look for unknown access in the logs. Clean: remove the secret from the project, with the security lead. Prevent: stop the next one. The first step is highlighted, because deleting the file alone does not protect you.","items":[["key","Revoke the old secret"],["refresh-cw","Update the services that use it"],["search","Check the logs for unknown access"],["trash-2","Clean the project"],["shield-check","Prevent the next one"]],"hot":0,"hotlabel":"Before you delete anything","cols":5,"note":"Shortened from GitHub's guide, read in December 2026."}
:::

A new password can stop a live service, so call its owner at once. If the service must not stop, GitHub's guide allows another order: create the new secret, switch the service to it, then revoke the old one. GitHub warns that cleaning the history can disturb the whole team, so decide that step with your security lead.

To prevent the next case:

- **Give the assistant names, not values.** Keep the password in a password store or an environment variable, a named value outside the code.
- **Approve narrowly.** "Don't ask again" is fine for a harmless test command. It is a poor choice for a command with a login.
- **Treat the assistant's folder as sensitive.** Add its personal files to the ignore list of the project, so the rule reaches every colleague. The list does not remove a file that is already in the project. Include the folder in your secret scans.
- **Make reporting easy.** Say thank you to the person who finds a secret. A hidden mistake lasts longer.

## Three Small Steps

:::checklist
{"title":"This week","items":[["eye","Open the saved approvals of your AI assistant and read them (in Claude Code: `/permissions`)"],["key","If you see a secret, tell its owner and have it changed today, then delete the entry"],["git-branch","Ask if your team's ignore list covers the folders of AI tools"]]}
:::

## What the Law Says: UK, EU, World

A public password is not automatically a personal data breach. It can become one if somebody uses it to reach data about people.

- **United Kingdom.** Under Article 33 of the UK GDPR, an organisation has 72 hours from the moment it becomes aware, where feasible, to tell the regulator about such a breach, unless a risk to people is unlikely. The regulator is now the Information Commission, which took over from the Information Commissioner's Office (ICO) on 30 September 2026. Section 1 of the Computer Misuse Act 1990 makes it an offence to access a computer when you know that you have no authority. A password that you found gives you no permission, so do not test other people's secrets.
- **European Union.** The EU GDPR is a separate law with its own 72-hour rule.
- **Rest of the world.** Rules differ by country.

More is in the guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

## Sources

We read these pages in December 2026, except the text of the EU GDPR, which is here for reference. We did not open Apiiro's own report: its numbers come from the press and from an article by one of its researchers.

- [DevOps.com, report on the Apiiro study, 10 November 2026](https://devops.com/the-convenience-click-that-put-2539-secrets-on-public-github)
- [SecurityBrief, opinion article by an Apiiro researcher (vendor), 24 November 2026](https://securitybrief.com.au/story/don-t-ask-again-the-ai-coding-agent-habit-that-leaked-developers-passwords-and-the-fix-that-followed)
- [Dark Reading, report with Anthropic's reply, 10 November 2026](https://darkreading.com/cyber-risk/ai-coding-agents-leak-secrets-github)
- [GitGuardian (vendor), its own count, on Security Boulevard, 9 November 2026](https://securityboulevard.com/2026/11/claude-code-settings-local-json-secrets-github-docker-hub/)
- [InfoWorld, report on the GitGuardian study, 11 November 2026](https://www.infoworld.com/article/4247344/claude-codes-dont-ask-again-button-has-a-secrets-spilling-problem.html)
- [Anthropic (the maker), documentation on settings files, no date shown](https://code.claude.com/docs/en/settings)
- [Anthropic (the maker), change list, version 2.1.323, 12 November 2026](https://code.claude.com/docs/en/changelog)
- [GitHub, guide to repairing a leaked secret, no date shown](https://docs.github.com/en/enterprise-cloud@latest/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret)
- [UK legislation, UK GDPR, Article 33](https://www.legislation.gov.uk/eur/2016/679/article/33)
- [GOV.UK, Information Commission succeeds the ICO, 30 September 2026](https://www.gov.uk/government/news/information-commission-succeeds-the-ico-as-uks-data-protection-regulator)
- [UK legislation, Computer Misuse Act 1990, section 1](https://www.legislation.gov.uk/ukpga/1990/18/section/1)
- [EU GDPR, Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
