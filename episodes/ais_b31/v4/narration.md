# 2,539 Secrets on GitHub: When the Assistant Writes Them Down: narration

Presenter: Ada (AI-generated presenter, labelled on screen).

## Part 1 (584 words)

**ADA:** One click on "don't ask again" can write your password into a file. If that file goes public with the project, so does the password.

I'm Ada, an AI-generated presenter. I'll show you how it happens. Then you get five steps for the day you find a secret.

A secret is a password, an access key or a similar code that opens a system. GitHub is a website where developers store and share code, often in public.

In November 2026, security vendor Apiiro published a study about an AI coding assistant, Claude Code. The press reported 2,539 different secrets, in 1,994 public projects. That includes older file versions and saved conversations. The researchers didn't test whether those secrets still worked.

Four days later, another security vendor, GitGuardian, published a much higher count. It counted something else, so please don't add the two numbers.

Neither study is proof of an attack. They count secrets that were visible, not secrets that were misused. The Apiiro study also doesn't show who published them.

How did the passwords get there? The assistant asks before it runs a command. The user approved, and chose "don't ask again". The assistant saved the approved command in a settings file inside the project. If the command held a password, the password was saved too. The user wanted fewer questions, and got a written record.

The maker, Anthropic, has since changed the product. Its change list of 12 November 2026 covers approvals that look like they hold a secret. They now last for one session, and are not saved. Some may still be missed, and files from before the update still need a check.

The problem is also wider than one product. GitGuardian looked at the settings files of 30 AI agents. It found secrets in all of these file types.

Here's an invented example. A report developer asks an assistant to test a database query. The command holds the password of the reporting account. He's asked five times, so he chooses "don't ask again". A month later, the team shares that folder with a supplier. A colleague notices the file in a review.

What now? It's tempting to delete the file and feel safe. But old versions stay in the project's history, and other people may have copies. So here's the order from GitHub's own guide, in short.

First, revoke the old secret, and create a new one. Call the service owner at once, because a new password can stop a live service. If the service must not stop, the guide allows another order: create, switch, then revoke.

Second, update the services that use it. Third, check the logs for unknown access.

Fourth, clean the project. Decide that step with your security lead, because it can disturb the whole team.

Fifth, prevent the next one. Give the assistant names, not values. Keep the password in a password store, and let the command use only its name. "Don't ask again" is fine for a harmless test command. It's a poor choice for a command with a login.

And say thank you to the person who finds a secret. A hidden mistake lasts longer.

This week, open the saved approvals of your AI assistant and read them. In Claude Code, the command is slash permissions. Then ask if your team's ignore list covers the folders of AI tools.

This is general information, not legal advice. Rules and products change, so check the current page. The sources are in the article on the SCAITECHS website.
