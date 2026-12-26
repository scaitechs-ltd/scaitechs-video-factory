---
title: Where Does My Data Go?
lead: You type a question into an AI tool and press Enter. A few seconds later you have an answer. But where did your words go, who can see them, and how long do they stay there? Here is the journey in plain English, with three kinds of account compared.
theme: other
updated: 24 December 2026
photo: fiber
---
## Follow One Question From Your Keyboard

The text that you type is called a **prompt**. Files and pictures travel with it. With an online AI tool, the answer is not made on your laptop. It is made on a **server**, a powerful computer that belongs to the supplier or is rented by it.

:::fig chain
{"title":"The Journey of a Prompt","alt":"Five boxes from left to right. You type a prompt and perhaps add a file. The app sends it over the internet. The supplier's server runs the AI model and writes the answer. A copy of the question and the answer is stored. Later, the copy may be used for training, read in a check, or deleted. The storage box is highlighted, because the rules differ most there.","items":[["laptop","You type","Text, files, pictures"],["cloud","The app sends","Over the internet"],["server-cog","The model answers","On a server"],["database","A copy is stored","Days, months or years"],["route","What comes next","Training, checks, deletion"]],"key":3,"good":"You see the answer in seconds","bad":"You do not see the stored copy"}
:::

The first three steps are similar in most online tools. The last two depend on your account, your settings and the contract. So ask four questions: is it **stored**, is it used for **training**, can **people** read it, and when is it **deleted**?

## Training Means Learning From Examples

**Training** is the work of building or improving an AI model with a very large number of examples. If your chats are used, they become part of those examples.

This does not mean that the next user will see your text. But you cannot easily take it back. Deleting a chat normally removes it from your history, but some copies can stay longer. Do not assume that it also removes what a model has already learned.

## Three Kinds of Account, Three Different Answers

:::fig matrix
{"title":"The Same Prompt in Three Places","alt":"A table with three cases. Free personal account: training is often allowed until you switch it off, the supplier's staff may read some chats, and you control the settings alone. Business account: the two suppliers checked say that they do not train their main models on business chats, at least by default, access is limited by contract, and your company sets the storage time. Model inside the company: the text can stay on company computers, your own IT team may have access, and your company decides on storage and deletion.","heads":["Free personal","Business","Inside the company"],"rows":[{"icon":"graduation-cap","label":"Training","color":"blue","cells":["Often yes, until you switch it off","Usually no, check the contract","Your company decides"]},{"icon":"eye","label":"Who may read","color":"purple","cells":["Supplier staff, in some cases","Your administrators, some supplier staff","Your own IT team"]},{"icon":"trash-2","label":"Deletion","color":"teal","cells":["Your settings, with exceptions","Your company's rules","Your company's rules"]}],"note":"General picture, December 2026. Each product is different."}
:::

A paid personal account is still a personal account.

A business account is not private from your employer. An administrator can often search, export or delete chats.

A model inside the company can keep prompts on its own machines. But somebody must still protect the logs (records of use), the backups (safety copies) and the access rights.

## What Three Large Suppliers Write

We read these official pages in December 2026. They are the suppliers' own descriptions, and we did not test them. The list is not a ranking, and other suppliers have their own rules.

- **OpenAI (ChatGPT).** Personal chats are used for training while the setting "Improve the model for everyone" is on. Temporary chats are not used for training and are deleted after 30 days. Business products are not used for training by default. For its Business plan, authorised staff may look at content for support, legal reasons and abuse checks. Abuse means forbidden use of the tool. Outside contractors may look only for abuse checks. Pages dated 8 January and 6 May 2026.
- **Google (Gemini app).** For personal accounts of adults, training on chats is on by default, and a setting switches it off. If you then send feedback, that chat may still be used. People can review some chats even when training is off. Google asks users not to enter confidential information. Work and school accounts can have other terms. Main page dated 14 December 2026.
- **Microsoft (Copilot for work).** Prompts and answers are stored, but not used to train the foundation models, which are the large models behind the tool. Company administrators can search them and set how long they stay. Microsoft says that these services have opted out of human abuse review. If web search is used, search words based on your prompt go to Bing. Page dated 9 December 2026.

:::warn
**These pages change.** Open the supplier's page today, and check the name of your exact product and plan.
:::

## Delete Does Not Always Mean Now

The Gemini page shows that different copies have different lives.

:::fig bars
{"title":"How Long One Supplier Keeps Chats","alt":"Four bars with periods from Google's Gemini page of 14 December 2026, in months. With history switched off: about 2 months. Shortest automatic deletion that you can choose: 3 months. Standard automatic deletion: 18 months. Chats that a person has reviewed: up to 36 months, even if you delete the chat.","items":[["History off (about)",2,"2 months"],["Shortest auto-delete",3,"3 months"],["Standard auto-delete",18,"18 months"],["Reviewed by a person",36,"3 years",true]],"why":"A reviewed chat can stay for up to 3 years, even after you delete it","note":"Source: Google, Gemini Apps Privacy Hub, 14 December 2026. Personal accounts."}
:::

Law can also make a supplier keep data for longer. The safest text is the text that you never sent. See [ten things never to paste into an open AI tool](/insights-ai-never-paste).

## One Good Example and One Bad One

**Good, and real.** The UK data protection regulator, the Information Commission (until 30 September 2026 the Information Commissioner's Office, ICO), published its own staff policy in August 2025. Its people use only approved AI tools on approved devices. Personal or confidential information goes in only when the ICO has permitted it. That version was due for review in August 2026, so a newer one may exist.

:::case
{"title":"The Private Account","what":"A support analyst used her free account to shorten a customer ticket. It held a name, a phone number and a complaint.","why":"The company tool was slow that day. She thought that deleting the chat would remove everything at once.","fix":"She told her data protection lead the same day. The team now uses the company tool, with invented names in examples."}
:::

If you have pasted something by mistake, tell your data protection contact at once, as she did. If it was a password or a key, tell your IT security team too, so that it is changed at once. It can happen to anyone, and the company may need to act quickly.

## What the Law and Guidance Say: UK, EU, World

- **United Kingdom.** UK GDPR and the Data Protection Act 2018 apply when a prompt contains personal data, which is information about a person. ICO guidance of November 2022 says that buying an AI system does not move the legal responsibility to the supplier. It also tells organisations to check transfers to other countries. It is an older text, so look for updates.
- **European Union.** The EU GDPR is a separate law. It also covers personal data in prompts, and has its own rules for suppliers and for transfers outside the EU.
- **Rest of the world.** Rules differ by country, and the place of the server can matter.

More is in the guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This section describes the position on 23 December 2026. This is general information, not legal advice.

:::checklist
{"title":"Try it now","items":[["user","Open your AI tool. Is the account personal or business?"],["settings","Find the data settings. Is training on or off?"],["calendar","Find how long chats are kept. Note the answer and the date"]]}
:::

**Next in this series:** AI and Your Database: The Basics

## Sources

- [ICO, How to use AI and personal data appropriately and lawfully, 8 November 2022](https://ico.org.uk/media2/migrated/4022261/how-to-use-ai-and-personal-data.pdf)
- [ICO, list of its policies, with the Internal AI Use Policy of August 2025](https://ico.org.uk/about-the-ico/our-information/policies-and-procedures/)
- [UK legislation, Data Protection Act 2018](https://www.legislation.gov.uk/ukpga/2018/12/contents)
- [EU GDPR, Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [OpenAI, How ChatGPT learns about the world while protecting privacy, 6 May 2026](https://openai.com/index/how-chatgpt-protects-privacy/)
- [OpenAI, Enterprise privacy, 8 January 2026](https://openai.com/enterprise-privacy/)
- [Google, Gemini Apps Privacy Hub, 14 December 2026](https://support.google.com/gemini/answer/13594961?hl=en)
- [Google, Gemini history and training settings, no date shown, read in December 2026](https://support.google.com/gemini/answer/13278892?hl=en)
- [Microsoft, Data, Privacy, and Security for Microsoft Copilot, 9 December 2026](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-privacy)
