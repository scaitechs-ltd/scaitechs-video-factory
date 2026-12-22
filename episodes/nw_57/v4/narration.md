# Maximo Visual Inspection 9.2: Which Old Models Stop Working: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1444. Estimated runtime at 150 wpm: 9:38 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** Which old models stop working in Maximo Visual Inspection nine point two?

IBM's release note doesn't name one. An independent blog says that two families are gone.

If a camera is checking your equipment tonight, that gap is worth ten minutes of your time.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn what IBM has already limited, what to ask about the rest, how to find models that everyone forgot, and how to prove that a new one is good enough.

## Part 2 (360 words, about 2.4 min)

### Why a model can stop

**ADA:** Maximo Visual Inspection teaches a computer to recognise things in pictures. People label the images: this is a crack, this isn't. The model learns, and then it judges new pictures by itself.

We tend to think of a trained model as a document. Save it, open it in ten years.

It's closer to a video cassette. The film may be perfect. You still need the machine.

A model has two parts. One is what it learned. The other is the model type, the software design that runs it. If the vendor removes the type, what the model learned is no use on its own.

### What IBM has said

**ADA:** Here's what IBM's own pages say.

Custom models aren't supported from version eight point seven.

One design for finding objects, called S S D, can't be trained from nine point one. But you can still import and deploy it.

And action detection models aren't for local use on Edge. Edge is the part that runs on a device close to the camera.

### What still needs IBM's word

**ADA:** Now the less certain part. The blog is The Maximo Guys. It reports that Caffè and Darknet models are removed in nine point two. Those are older software frameworks that some designs run on.

It also reports that S S D and Google Net, a design for classifying objects, still work but are deprecated.

Deprecated means that it works today, and the vendor plans to remove it. Removed means that it's gone. Treat the first word as a date in your calendar.

The blog cites an IBM page that we couldn't open on the twenty-second of December 2026. And the release note, which we could read, names no removed model type.

So this is a reason to ask IBM. It isn't an answer.

**CHALLENGER:** Can't I just look at the type on the screen?

**ADA:** Not safely. The type on the screen may not show the framework underneath. Ask IBM which of your types used Caffè or Darknet.

Ask about your graphics processors too. IBM ended support for the Nvidia Kepler family in nine point zero. The same blog says that Pascal processors aren't supported in nine point two. Confirm that before you plan the upgrade.

## Part 3 (208 words, about 1.4 min)

### Four questions, not one

**ADA:** When you write to IBM, don't ask, "Is this model supported?" It's too vague, because a type can lose its abilities one at a time.

Ask four questions. Can nine point two train this type? Can it run a model that was trained earlier? Do edge and mobile devices still accept it? And can we import an exported copy?

S S D shows why. From nine point one, the answer is no for training, and yes for import and deployment. One word, "supported", would hide all of that.

### Find the forgotten ones

**ADA:** Next, make a list. Most teams can name the two models in production.

They forget the pilot that one site still uses. The copy on a device in a cabinet. The export on a shared drive. The private project of somebody who left.

For each model, write its name, its task, its type, the release that trained it, where it runs, and who owns it. Add its data set, and when it was last used.

Copy the type exactly as the product shows it. Two names that look alike can be two designs.

Then ask one blunt question. If this model stopped tomorrow, who would notice?

If the answer is nobody, retire it. That's the cheapest migration you'll ever do.

## Part 4 (122 words, about 0.8 min)

### Save the pictures

**ADA:** Here's the mistake that hurts most. Teams protect the models, and forget the pictures.

If you have the images and their labels, you can train a new model. If you have images without labels, somebody must label them again. If you have only the model file, you can't retrain it. You start again with a camera.

So export the data sets before the upgrade. Then open one, and check that the images and the labels are both there. An export that nobody has opened is a hope, not a backup.

And be careful with what the pictures show. They can include people, vehicles or access points. Ask your data protection lead how long you may keep them, and who may see them.

## Part 5 (362 words, about 2.4 min)

### Is the new model good enough?

**ADA:** Suppose you've retrained a model. It will never behave exactly like the old one. So does the difference matter?

Version nine point two helps here. IBM added a check of a trained model against ground truth. That means images with answers that people have confirmed.

Two numbers tell most of the story. Recall is the share of real defects that the model finds. Precision is the share of its alarms that are real.

### Four hundred pictures

**ADA:** Here's a worked example, and it's invented. You have four hundred test images that neither model saw in training. A person has confirmed that eighty show a defect.

The old model finds seventy-two of the eighty. That's a recall of ninety per cent. It also raises twenty false alarms.

The new model finds seventy-four. Recall goes up, to ninety-two and a half per cent. Everybody claps.

But it raises forty-four false alarms. Its precision falls from about seventy-eight per cent to about sixty-three.

**CHALLENGER:** So is the new one better or worse?

**ADA:** Count it in people. The new model finds two more defects, and it sends twenty-six more pictures for somebody to review.

For a crack in a pressure part, that may be a very good exchange. For scratched paint, it isn't. The software can't tell you which. The owner of the inspection can.

And check one more thing. Did the new model lose any defects that the old one found? It could find seventy-four and still miss three that the old model saw. A better total can hide a new blind spot.

### The night shift

**ADA:** Averages hide other things too. In another invented case, a retrained model passed with ninety-two per cent recall. A month later, one site reported missed defects.

Nearly all the test images were taken in daylight. That site inspected at night, with lamps.

So include a fixed share of images from each site, each camera and each kind of light. Then apply your limits to every group, not only to the total.

One firm line. A model supports an inspector. It doesn't replace one. Where a missed defect can hurt people, a competent person decides how the result is used, and what happens while the model is unavailable.

## Part 6 (207 words, about 1.4 min)

### Plan around the models

**ADA:** The order of work is simple. List every model. Get IBM's answer for each type. Export the data sets and the models. Retrain and test on a nine point two test system. Then run old and new side by side, before you upgrade production.

Start from a recent patch. In June 2026, IBM's catalogue told customers with a custom certificate issuer to wait for the July patch before installing nine point two. That patch followed on the thirtieth of July.

And ask which mix of server and edge versions is supported, and for how long.

### How long does it take?

**ADA:** Let's put days on it, with an invented estate of nine models.

Two are unused, so you retire them. No days at all.

Three use a type that IBM confirms. Two days of testing each. Six days.

Four need retraining, at five days each. Twenty days.

And one of those four has lost its labels. Add eight more.

Thirty-four working days. Almost a quarter of that pays for labels that nobody saved.

**CHALLENGER:** And if the upgrade goes wrong on the day?

**ADA:** Decide beforehand who can stop it, and until when. The simplest fallback is a person with a torch and a checklist, as long as people still remember how to do it.

## Part 7 (92 words, about 0.6 min)

### Tomorrow morning

**ADA:** So, tomorrow morning, three things.

Open the product, and write down every model with its exact type.

Send IBM the four questions, for each type and for your exact releases.

And find one data set. Export it, open it, and look for the labels.

The article on the Sky Tecks website has an inventory in Excel, and a script that compares two models and lists the defects that only the old one found.

**NARRATION:** Thanks for watching. Save the pictures first. A model you can train again. A lost label costs you days.
