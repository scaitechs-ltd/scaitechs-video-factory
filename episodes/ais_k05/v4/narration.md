# Pipelines, Checks and Lineage: Trust the Data Before the AI: narration

Presenter: Ada (AI-generated presenter, labelled on screen).

## Part 1 (460 words)

**ADA:** The AI said the pump had no open jobs, and the answer was wrong.

Last night, only half of the work orders had arrived. The assistant did not break. The load did, and nobody saw it. The example is invented, and so is pump P-101.

I'm Ada, an AI-generated presenter. Here are four steps to trust the data before you trust the AI. The examples use Palantir Foundry, but the ideas are not special to it.

SCAITECHS is independent and not a partner of Palantir. The product facts come from the vendor's documentation, read in December 2026.

First, know your pipeline. A pipeline moves and prepares the data, in the same way every time. Copy the work orders, clean the codes, check the rules, then join the jobs to the pump. Keep the raw copy as it arrived. If a rule was wrong, you can run the steps again.

Second, decide what stops the load. Ask one question: what is worse, old data or wrong data? If wrong data could send a person to the wrong pump, stop. If a phone number is missing, a warning may be enough. In Foundry, a data expectation can stop the job. A health check normally looks after the job has finished, and sends a message. So use one as the gate, and the other as the alarm. Then break one load on purpose, as a test. See what the screens and the assistant show after a stop.

Third, start with five rules, not fifty. Every job number is unique within its site. Every job belongs to a known pump. The number of rows matches the source, within an agreed margin. In our example, those three stop the load. The status is on the agreed list. The newest row is less than 26 hours old. Those two give a warning. Then give every alarm to one named person. A shared mailbox with 200 other warnings is where alarms go to retire.

Fourth, use lineage in both directions. Lineage is a map of where a value came from, and what depends on it. Read to the left when a number looks wrong. Which step, and which source, made it? Read to the right before you change a status code. Which tables and screens will notice? But the map only shows the way that the data took. It does not say that the data is true.

One small habit helps every reader. Show the date of the data next to every AI answer.

And work on a real pump still needs the site's own safety checks, by a competent person.

This is general information, not legal advice. Products and rules change, so check the current pages. The sources are in the article on the SCAITECHS website.
