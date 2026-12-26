# Why the UK's Cyber Experts Say You May Never Fully Fix Prompt Injection: narration

Presenter: Ada (AI-generated presenter, labelled on screen).

## Part 1 (441 words)

**ADA:** One sentence in a web form can trick an AI helper into changing your data. And there may never be a complete cure.

I'm Ada, an AI-generated presenter. You can't promise that the model is never fooled, but you can limit the damage. Here are four rules.

The warning comes from the National Cyber Security Centre, the UK's official cyber security body. In December 2025, it published a technical post about prompt injection. In this attack, an AI model reads a text, and the text works as an order. The owner never wanted that.

Database people know a similar problem, called SQL injection. That one has a well-known cure. The command travels in one place, and the value in another.

A language model has no such second place. Your rules, the question and the document all arrive as one stream of text. So the experts chose careful words. They say "may never", not "impossible".

Think of a helper with more rights than the person who asks. If a stranger can persuade the helper, the stranger borrows those rights.

Here's an invented example. An AI helper reads work orders from an open web form. It uses an administrator account, because that was quicker to set up. In a security test, a sentence in one request makes it close other people's orders. The team had a list of bad phrases, and that sentence wasn't on it.

So, first, lower the rights with the reader. If a model reads a stranger's text, give it no more rights than the stranger.

Second, put the limits in normal code. Use a fixed list, a read-only account or a maximum amount. Those limits don't change their mind. A sentence in the prompt can.

Third, don't trust a list of bad phrases. The same order can be written in endless ways.

Fourth, watch the failed tool calls. If one fails again and again, somebody may be testing the door.

Back to our helper. Now it has its own account, and can only suggest a priority from a fixed list. A person accepts the suggestion. The same test produces only a wrong suggestion.

What if your system can't accept the risk that stays? Then a language model may be the wrong choice for that job. The National Cyber Security Centre says so itself.

This week, list each AI feature that reads text from outside. Write next to it what it can change or send. Then pick the strongest one, and remove one right.

This is general information, not legal advice. Rules and products change, so check the current page. The sources are in the article on the SCAITECHS website.
