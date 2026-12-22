# Maximo Application Suite and SAP S/4HANA: Four Integration Routes Compared: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SAP = "S A P"; HANA = "Hana"; RFC = "R F C"; API = "A P I"; REST = "rest"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1421. Estimated runtime at 150 wpm: 9:28 plus a 20 s end card.

## Part 1 (91 words, about 0.6 min)

### Hook

**NARRATION:** A store receives a hundred filters. Five are broken, so they go back. And SAP proudly reports a hundred and five.

No error. No red light. One missing minus sign.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

There are four ways to connect Maximo Application Suite to SAP S four HANA. You'll see what each one is good at, how to score them for your own estate, and how to prove every evening that both systems tell the same story.

## Part 2 (127 words, about 0.8 min)

### Who owns what

**MARK:** Most trouble between Maximo and SAP doesn't come from the connection. It comes from two systems that both believe they own the same record.

So before you choose a tool, write down the owner. A common split goes like this. Maximo owns the work order, and SAP hears about the costs. Maximo raises the purchase request, and SAP turns it into an order. SAP owns that order, the invoice and the payment. And the receipt belongs wherever the storekeeper actually works.

It's a common split, not a law. Agree your own.

The hardest one is the item. The box of filters on the shelf. Who decides its number, its unit and its description? Pick one owner, or somebody will be matching filters by hand until they retire.

## Part 3 (347 words, about 2.3 min)

### Four routes

**MARK:** Now the routes.

Number one is IBM's own connector for SAP. It's been around for many years, and in December 2026 it's still in IBM's list of components for Manage nine point two. Its strength is ready business content, for purchasing, stock and finance.

It's also an add-on. IBM's licensing guide for version nine point one gives eighty AppPoints for each installation. AppPoints are the currency of the suite's licence. Confirm the figure for nine point two.

And check which SAP releases it supports. IBM has a page on exactly that, last changed in June 2026, but the answer sits behind a sign-in. So ask, in writing. Is our exact release of S four HANA supported with our release of Manage? What has to be installed on the SAP side? And which middleware, the software in the middle, is supported between the two?

Number two is SAP Integration Suite, SAP's own platform in the cloud. It speaks every dialect SAP speaks, including the classic business document, which SAP calls an I Doc. It can take those exactly once, and even in order, if the sending SAP system is set up for it. What it doesn't bring is the Maximo half. You build that.

Number three is another platform that you already run. Azure Logic Apps, for example, or IBM App Connect. You get ready adapters for SAP on Azure, and one team with one method. You still design the content yourselves. With App Connect, ask IBM what your licence covers.

Number four is the direct call. Maximo talks to a web address in SAP, or SAP calls Maximo, with nothing in between.

**CHALLENGER:** Direct sounds cheapest. Why not just do that?

**MARK:** For one small flow, it's honest and cheap. But there's no buffer. When SAP is down, Maximo feels it. Beyond two flows, you start rebuilding a middleware inside Maximo scripts, one clever fix at a time.

Whichever route you take, use only the interfaces that SAP has released for outside use. SAP publishes them in its Business Accelerator Hub. And never read or write SAP's tables directly.

## Part 4 (190 words, about 1.3 min)

### Score them, then argue

**MARK:** So how do you choose? Score them. Let's use an invented company, where SAP is the centre, a team already runs Integration Suite, and twelve flows are planned.

There are six questions, and each has a weight. Does it fit your S four HANA, with confirmation? Can it handle outages and repeats? Does your team have the skills? Then ready content, cost over five years, and whether it survives upgrades on both sides.

Each route gets one to five for each question. Integration Suite comes out at four point zero five. Another platform, three point four. IBM's connector, three point two five. Direct calls, two point one.

**CHALLENGER:** So Integration Suite wins. Done?

**MARK:** Look at why IBM's connector came third. On the first question it got a two, because nobody had confirmed the S four HANA release. That question carries a quarter of the weight.

Suppose IBM writes back and says yes, fully supported. The two becomes a five, and the total jumps to four point zero. Almost level with first place.

One email reopens the whole decision. So send that email first, before the workshop and definitely before the slides.

## Part 5 (203 words, about 1.4 min)

### The hundred and five

**MARK:** Now those filters. Same invented company. A store receives sixty on Monday and forty on Thursday. That's a hundred. On Friday, five broken ones go back.

Maximo sends the return as a receipt line with a negative quantity. Minus five. But the mapping in the middle removed the minus sign. So SAP added five, and the supplier's invoice didn't match anything.

The fix was to turn a negative line into a proper return document in SAP. Sixty, plus forty, minus five. Ninety-five.

That's the kind of problem that arrives in the second month, when the project party is over. There are others in the same family. An each in one system is a box in the other. A Maximo site isn't always one SAP plant. And a receipt dated last month is refused, because finance has closed that month.

### Where do the costs go?

**MARK:** One of them deserves an early meeting. Should every work order exist in SAP as its own cost object? Or should costs arrive as one daily total for each cost centre?

The first gives finance all the detail, and thousands of objects. The second is simple, and finance opens Maximo when it wants the detail. Both are valid. Changing your mind later is expensive.

## Part 6 (266 words, about 1.8 min)

### Safe to repeat

**MARK:** Next, the network. It likes to fail after the work is done and just before the answer arrives. SAP has posted the receipt. Maximo never hears about it. So the sender sends it again.

Without protection, your stock and your costs count twice.

The cure is a key. Every receipt carries one, and the receiving side asks a simple question. Have I seen you before? If yes, skip it.

Choose the key with care. The order number won't do, because one order has many receipts. The site plus the receipt's transaction number works. And it has to stay the same on every attempt. A fresh random number each time is a new disguise for the same message.

Then bring SAP's document number back, and store it in Maximo. One day an auditor will ask how you get from one system to the other. You'll want that to be a short conversation.

### Compare every evening

**CHALLENGER:** If the interface monitor is all green, do we need to compare anything?

**MARK:** Yes, because a monitor reports what failed. It can't report what was never sent.

So each evening, take the day's receipts from both systems and compare them. Missing in SAP. Missing in Maximo. Quantity differs. Amount differs. The article has a query for that, and it runs on DB2, ORACLE and SQL SERVER. It only reads.

Then write one line for the business. In our invented company, one month had twelve hundred receipts. Eleven hundred and eighty posted. Twelve refused. Eight still waiting. It adds up, so nothing is unexplained. And the twenty open ones each have an owner and a date.

## Part 7 (197 words, about 1.3 min)

### Tomorrow morning

**MARK:** Tomorrow morning, take one sheet of paper. Write down five records. Work order, purchase request, purchase order, receipt, invoice. Put one owner beside each. Then show it to somebody in finance and somebody in the stores. If they both nod, you're ahead of many projects.

Then send IBM and SAP your questions.

When you start to build, build one flow, end to end. The request goes out, the order number comes back. Test a repeat, a return, a full reversal and a closed month. And start the evening comparison before go-live, not after the first argument.

One more thing. If SAP itself is moving to S four HANA, don't connect Maximo twice. Put a stable message format in the middle. Then only one side changes when SAP switches.

### Close

**MARK:** The scoring sheet is a free Excel file, linked in the article on the SCAITECHS website, and the evening comparison is in there too. Change the weights and watch the order change. That's when the useful argument starts.

And please, look after your minus signs.

**NARRATION:** Thanks for watching. The company, the scores and the filters were invented, so confirm every route with IBM and SAP for your own releases.
