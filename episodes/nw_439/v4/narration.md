# A Wall Screen People Look At: Design It for Five Metres and Ten Seconds: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; Power BI = "Power B I"; DAX = "dax"; UTC = "U T C"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1463. Estimated runtime at 150 wpm: 9:45 plus a 20 s end card.

## Part 1 (78 words, about 0.5 min)

### Hook

**NARRATION:** In a helpdesk, the big screen says that no job is waiting. The message is green and friendly.

Eleven jobs are waiting. The browser lost its sign-in during the night, and it's still showing the last picture.

**ADA:** I'm Ada, an AI-generated presenter. That helpdesk is invented.

You'll learn which figures belong on a wall, how large the letters must be, how to warn the room when the data is old, and what must never be on public view.

## Part 2 (253 words, about 1.7 min)

### Who looks up?

**ADA:** A report on a laptop has one reader, a mouse, and several minutes. A wall screen has a room full of people. They look up for a few seconds, and they can't click. The laptop is about half a metre from its reader. The wall may be three to eight metres away. A page made for the first job fails at the second.

So before you draw anything, write one sentence. Who looks up, and what do they do next?

"The shift leader sees a job that nobody has accepted, and phones an engineer." That's a good answer. "Management wants a screen" is not.

### Only actions on the wall

**ADA:** Then test every figure with one question. If this number changes in the next hour, who in this room does something?

Emergency jobs that nobody has accepted? Someone can phone now. Jobs that reach their target within the hour? There's still time to act. Calls waiting? A colleague can pick up.

But last month's on-time result? Nobody can change it today. It belongs in a report. Asset records without a serial number? That's a task for a list, not for a room.

Three to five figures are usually enough. Beside each one, say what's good or bad, in words. "Not accepted, three, limit zero." A person who started this morning understands that. A large number three, alone, tells them nothing.

And show the calm state too. When no job is waiting, let the screen say, "Nothing is waiting." An empty box could also mean that the data has stopped.

## Part 3 (281 words, about 1.9 min)

### How big is big enough?

**ADA:** Text that looks huge on your desk can be impossible to read from the back of the room. What counts is the angle that a letter fills in your eye. It's measured in minutes of arc, and one degree has sixty of them.

We plan with twenty, for the height of a capital letter. That starting value is our own, and it isn't a rule from a standard. The sizes assume a fifty-five inch screen, filled by a report page seven hundred and twenty pixels high, and a font whose capitals are seventy per cent of its size.

If the last reader sits two metres away, plan for about thirteen points. At three metres, about twenty. At five metres, about thirty-three, with capitals about twenty-nine millimetres high on the screen. At eight metres, about fifty-two.

And that's the smallest text on the page, labels and units included. Your key figures should be much larger.

**CHALLENGER:** Fifty-two points for a label? Nothing will fit!

**ADA:** Then something has to leave the page. Remove content. Don't shrink the letters.

After that, forget the formula, and test. Put the page on the real screen. Stand where the last person sits, and read every word aloud. Then ask a colleague who didn't build the page to do the same.

### Don't rotate if you can avoid it

**ADA:** Rotation looks like a free way to show more. It isn't free. With three pages, twenty seconds each, a person who looks up has one chance in three of seeing the urgent page. They may wait up to forty seconds for it.

If you must rotate, repeat the urgent figures at the top of every page. Better still, give the second subject its own screen, in another place.

## Part 4 (219 words, about 1.5 min)

### Wrong, and looking fine

**ADA:** The worst wall screen is wrong, and looks fine. The load stopped at ten past six. Now it's eleven o'clock, and "not accepted, zero" is still up there.

So record the finish time of every good load, in UTC, the common world time. Then show the age of the data. In our example, after sixty minutes, the screen says, "Old data." Sixty is only an example. Choose about twice your normal gap between loads.

The article has a measure for this. It also catches a load time in the future, because a load that writes local time by mistake could make old data look fresh. And if it finds no load time at all, it says so. We couldn't run DAX for this article, so test it with an old, a new, a future and an empty load time.

But the measure has a weakness. It's calculated only when the page asks for data again. If the whole page freezes, the friendly message freezes with it.

So add something very simple. Print the time of the last load as plain text, in local time. Then hang a normal clock beside the screen. Now anybody can compare the two.

That's the answer for our helpdesk, too. Print the load time, hang the clock, and let the morning shift compare them.

## Part 5 (222 words, about 1.5 min)

### Does the page really refresh?

**ADA:** New data doesn't always reach a page that's already open. In Power BI, it depends on how the report reads its data. These points come from Microsoft's documentation, read in December 2026.

Automatic page refresh works with DirectQuery, and with some other live sources. On shared capacity, the shortest interval is thirty minutes. On Premium, Premium Per User or Fabric capacity, the administrator sets the limit.

If all your data is imported, automatic page refresh isn't available. An open page then updates after a model refresh only for users with write permission.

And here's what people miss. A wall screen should run under an account that can only view. That's exactly the account whose open page stays old.

**CHALLENGER:** Then why not give the screen's account more rights?

**ADA:** Because it runs on a computer that everyone can touch. Reload the browser on a schedule, or choose a live source for this one page.

Whatever you choose, test it. Run a new load while the page is open, and don't touch anything. Did the new figures arrive?

Microsoft Fabric also has Real-Time Dashboards, with a kiosk mode for screens like this. It hides the controls, blocks clicks, and keeps the time of the last refresh visible. It's a different product from a Power BI report, so check the licence and the data source first.

## Part 6 (256 words, about 1.7 min)

### Readers you didn't invite

**ADA:** Visitors, cleaners, contractors, and anyone who sees a photo of the office. They all read your wall.

So don't show names of residents or callers, phone numbers, private addresses, door codes or health details. And don't show free text from a job, because it can hold any of these. Use the job number, the area and the trade. Name a building only if that doesn't point to one household or one person.

Think of your own team too. A ranking of engineers by closed jobs punishes the person who took the hard repair, in front of visitors. Initials, staff numbers and a team of one point to a person, just as a name does. Show the work that waits, not who is slow. A question about one person's work belongs in a private talk, never on the wall.

Without names, it can still be personal data, because people in the room may know who is meant. If you're in doubt, ask whoever is responsible for data protection, before the screen goes up. The UK's data protection regulator publishes guidance on monitoring workers, and other countries have their own rules.

And in Power BI, a hidden page isn't a security measure. Access to a report gives access to the whole data model behind it, unless row-level security limits it. So build a small, separate report for the wall, on a model with no names and no free text. Give the screen its own view-only account, check which licence it needs, and never leave a manager signed in.

## Part 7 (154 words, about 1.0 min)

### Tomorrow morning

**ADA:** Tomorrow morning, put a sheet of paper under your screen, and leave it there for two weeks. When a figure makes someone act, they add a tick beside it. Nobody signs. The sheet tests the screen, not the staff.

After two weeks, figures without a tick leave the wall. If there's no tick at all, switch the screen off, and save the effort.

The monthly figures that leave the wall can live in a report. And if people need to hear about one single job, send an alert, and don't use a screen.

### Close

**ADA:** A wall screen earns its place when somebody looks up, and then does something.

The table of letter sizes, the measure and the checklist are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The figures and the helpdesk were invented. Test the refresh and the warning on your own release, with your own account, before you trust the wall.
