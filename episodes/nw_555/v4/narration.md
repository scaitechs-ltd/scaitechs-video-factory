# 2,539 Secrets on GitHub: When the Assistant Writes Them Down: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; GDPR = "G D P R". Read at about 150 words a minute.

Spoken words: 1460. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (78 words, about 0.5 min)
### Hook

**NARRATION:** You wanted fewer questions, and your password ended up in a file. Nobody stole it. Somebody was asked the same thing once too often, and clicked the friendly option.

**ADA:** I'm Ada, an AI-generated presenter.

In ten minutes, you'll be able to do three things. Explain how a password travels from a command to a public page. Read a frightening number without being frightened by the wrong part. And if you find a secret, do the right thing first.

## Part 2 (213 words, about 1.4 min)
### Three words

**ADA:** Three words first. A secret is a password, an access key, or a similar code that opens a system. GitHub is a website where developers store and share code, often in public. And a repository is one project there.

### Four boxes

**ADA:** Now draw four boxes in a row.

Box one is a command. Somebody asks an AI coding assistant to do a job, and the command has a password typed into it.

Box two is the approval. The assistant in this story is Claude Code, made by Anthropic. It asks before it runs a command. One of the answers is, "Yes, and don't ask again".

Box three is a file. To remember your answer, the assistant saves the approved command in a settings file, inside the project. It saves the whole command. The password too.

Box four is the internet. If the project goes onto a public page, the file goes with it.

Box three is the one to remember. That's where the secret is written down, and there's no clear sign that it happened.

**CHALLENGER:** So the assistant did exactly what I asked?

**ADA:** Yes. You asked it to remember, and it remembered. The saved password is a side effect, and it's easy to miss.

The product has changed since these studies. We'll come to that.

## Part 3 (230 words, about 1.5 min)
### What the number counts

**ADA:** Now the number in the title. It comes from a company that sells security products. You'll find its name in the article. Its study was published on the fifth of November 2026. We didn't open the report itself. The numbers come from the press, and from an article by one of its researchers. So this is a vendor study, and we read the label carefully.

The researchers first looked at about a hundred and four thousand public copies of the personal settings file. Roughly one in a hundred held what they counted as real secrets. Among them were three hundred and seventy-nine database passwords.

Then they searched more widely. They added older versions of the files, settings that teams share on purpose, and saved conversations with the assistant. So the total became two thousand five hundred and thirty-nine different secrets.

### Two studies, two rulers

**ADA:** Four days later, a second vendor, GitGuardian, published its own count. Thirty-one thousand and eighty-eight.

**CHALLENGER:** That's about twelve times as many. Which one is right?

**ADA:** They measured different things. The first study looked at several kinds of file. GitGuardian looked at one kind only, but at every version uploaded since January 2025. So please don't add them up.

There's a second difference. The first study didn't test whether its secrets still worked. GitGuardian ran an automatic check. Five thousand three hundred and forty-three worked at the moment they were found.

## Part 4 (235 words, about 1.6 min)
### What we don't know

**ADA:** These studies don't say how many secrets were misused. They count secrets that were visible. And they don't describe a break-in at GitHub.

They don't prove that the assistant did the uploading, either. Claude Code had worked on a change to the settings file in about half of the projects checked for this. The study says that this doesn't show who published the secret.

**CHALLENGER:** Wasn't there any protection?

**ADA:** A partial one. Anthropic's documentation says that the assistant keeps the personal file out of Git when it creates that file. Git is the tool that tracks the versions of a project. But the rule sits on one developer's computer. It doesn't travel to a colleague's copy.

### The falling curve

**ADA:** GitGuardian counted what turned up in new uploads, month by month. In April 2026, more than twelve thousand occurrences. In October, nine hundred and fifty-nine. The vendor lists possible reasons for the fall, but it has no proof.

And the product has changed. The maker's change list for version two point one point three two three is dated the twelfth of November 2026. It says that an approval that looks like it holds a secret now lasts for one session, and isn't saved.

"Looks like" is the part to notice. The list doesn't say how a secret is recognised, so some may still be missed. Check your version. And files saved before the update still need a pair of eyes.

## Part 5 (255 words, about 1.7 min)
### Not only one product

**ADA:** Do you use a different assistant? GitGuardian looked at the settings files of thirty AI agents. It found secrets in all of these file types.

Assistants remember things in settings, logs and notes. Each one is a new place to check.

**CHALLENGER:** We already scan our code for passwords. Doesn't that catch it?

**ADA:** Maybe not all of it. In the first study, two well-known free scanners together missed about one in five of the affected files. A password in the middle of a long command doesn't always look like a key.

And code isn't the only way out. The same kind of file was found inside published container images. A container image is a package that holds a program, and everything it needs. If the image is already public, deleting the file from your code doesn't change it.

### The fifth question

**ADA:** A small, invented story.

A report developer wants to test a database query with his assistant. The password of the reporting account is in the command. The assistant asks. He says yes. It asks again. After the fifth time, he chooses "don't ask again", and gets on with his day.

A month later, his team shares the project folder with a supplier. That includes one small file that nobody has ever opened.

Then a colleague does a review, reads that file, and goes rather quiet.

What they did next was right, and so was the order. They changed the password. Then they checked the logs. Then they removed the file, and asked the supplier to delete its copy.

## Part 6 (337 words, about 2.2 min)
### Change the secret first

**ADA:** Why not delete the file first? Because that alone doesn't protect you. Old versions stay in the history of the project. Other people may have copies.

So here's the order, shortened from GitHub's own guide. Revoke the old secret, and create a new one. Update the services that use it. Check the logs for access you don't recognise. Clean the project. And prevent the next one.

**CHALLENGER:** But if I change that password now, I stop a live service.

**ADA:** You might. So call its owner at once. If the service must not stop, the guide allows another order. Create the new secret, switch the service to it, and then revoke the old one.

Cleaning the history can disturb the whole team, so decide that step with your security lead.

### Names, not values

**ADA:** How do you prevent the next one? Give the assistant names, not values. The password stays in a password store, and the command holds only its name. If that command is saved, the file says where to ask, not what the answer is.

Approve narrowly. For a harmless test command, "don't ask again" is fine. For a command with a login, it's a poor choice.

Put the assistant's personal files on the ignore list of the project itself, so that the rule reaches every colleague. But that list doesn't remove a file that is already in the project.

And if somebody finds a secret, say thank you. A hidden mistake lives longer.

### Two points of law

**ADA:** A public password isn't automatically a personal data breach. It can become one if somebody uses it to reach data about people. In the UK, an organisation then has to tell the regulator, unless a risk to people is unlikely. The limit is seventy-two hours from becoming aware, where feasible. The EU has its own seventy-two-hour rule, and elsewhere the rules differ.

And if you find somebody else's password, don't try it. In the UK, it's an offence to access a computer when you know that you have no authority. Finding a password gives you no permission.

## Part 7 (112 words, about 0.7 min)
### Tomorrow morning

**ADA:** Tomorrow morning, open the saved approvals of your AI assistant, and read them. In Claude Code, you type slash permissions.

If you see a secret, tell its owner, and have it changed the same day. Then delete the entry.

**CHALLENGER:** And if there's nothing in there?

**ADA:** Then enjoy your coffee, and ask the team one question. Does our ignore list cover the folders of our AI tools?

### Close

**NARRATION:** Thanks for watching. The story of the report developer was invented. The studies are real, and both come from vendors. This is general information, not legal advice. Products and rules change, so check the current pages. The sources are with the article on the SCAITECHS website.
