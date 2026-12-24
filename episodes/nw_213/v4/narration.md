# Do You Need Middleware for Maximo? App Connect, Logic Apps, MuleSoft or None: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks". Read at about 150 words a minute.

Spoken words: 1354. Estimated runtime at 150 wpm: 9:02 plus a 20 s end card.

## Part 1 (81 words, about 0.5 min)

### Hook

**NARRATION:** Six systems that talk only to Maximo need six connections. Buy an integration platform to tidy that up, and you'll have seven.

And a new system to patch.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

A platform can still be the right choice. So here are five jobs that justify one, four options with facts you can check, and a small sum that tells you when it starts to pay.

## Part 2 (116 words, about 0.8 min)

### The famous drawing

**ADA:** Middleware is a platform that sits between systems, and carries data from one to another.

You may know the drawing that sells it. Ten systems, all talking to each other. That can need forty-five connections. It looks like a plate of spaghetti. Put a platform in the middle, and you need ten. Beautiful.

Now draw your own. In many maintenance estates, it isn't spaghetti. It's a star, with Maximo in the centre. The partners don't talk to each other. They talk to Maximo.

So with six partners, the platform adds a line. Six to the partners, and one to Maximo.

Counting lines is a weak reason to buy. Look at the work inside each line instead.

## Part 3 (142 words, about 0.9 min)

### Five jobs

**ADA:** Maximo already has queues, retries, mapping and an error screen. A platform earns its place when it does something that Maximo shouldn't.

There are five such jobs.

Translate: change formats and codes between systems. Share: send one event to several receivers. Combine: join data from two systems before you deliver it. Connect: speak a protocol that Maximo doesn't speak. And watch: see all the company's interfaces in one place.

Take your list of interfaces, and mark the jobs that each one really needs. Say you send approved purchase orders to one finance system, in a format it accepts. How many of the five? None.

**CHALLENGER:** But wouldn't a platform finally sort out our supplier data?

**ADA:** Only if somebody has decided who owns it. If nobody knows which system is right about a supplier, middleware moves the confusion around faster. Agree the owner first.

## Part 4 (347 words, about 2.3 min)

### No platform, or App Connect

**ADA:** Four options, then. These facts come from the vendors' own pages, as they stood in December twenty twenty-six. Products and limits change, so confirm them for your version.

Option one: no platform. Maximo sends data out, takes it in, and answers questions through its own interface. You need no platform licence. But when a partner changes a format, that's a change in Maximo.

Option two: IBM App Connect. Version thirteen of App Connect Enterprise has two ready parts for Maximo. One reacts when an object is new or updated. The other creates, retrieves, updates and deletes. Calls are synchronous, which means that the caller waits, and the timeout is sixty seconds by default.

Two questions for IBM. Which Maximo versions are supported? The page doesn't say. And what does the licence cover? IBM's documentation says that a restricted-use licence comes with version eight point nine or later of the suite. But that page is about the connectors between IBM products. So ask which of your flows it includes.

### Logic Apps, or MuleSoft

**ADA:** Option three: Azure Logic Apps, managed by Microsoft. We didn't find a ready Maximo connector from Microsoft. That's still to confirm in Microsoft's own list. A workflow can call Maximo over the web instead.

Here, the limits matter more than the connector. A web call may last a hundred and twenty seconds on the Consumption plan, and two hundred and twenty-five by default on Standard. And by default, a failed call is repeated, up to four times. That's helpful, unless the call says "create". Then you need a key, or you may create the same record twice.

Option four: MuleSoft. The Maximo connector on its exchange was published in March twenty eighteen. Version one, for Mule three. Support goes to the partner that built it. Don't start a new design on that without a written answer about support. A general web call to Maximo avoids the dependency.

In fact, ask every connector the same three things. Who maintains you? For which Maximo version? And when were you last released? A logo on a web page answers none of them.

## Part 5 (208 words, about 1.4 min)

### The sum on the back of an envelope

**ADA:** Now the money. Or rather, the days, because days are easier to be honest about.

A platform has a fixed cost every year. Somebody must patch it, secure it, watch it, and know it. In return, each interface should cost less to look after.

Invented numbers. One direct interface takes six days a year. On a platform, the same interface takes two. So you save four. And running the platform takes forty.

Forty divided by four is ten. That's your break-even point. Ten interfaces.

Look at the two sides. With six interfaces, direct work takes thirty-six days, and the platform fifty-two. With twenty, direct takes a hundred and twenty, and the platform eighty. The same product, a cost in one company and a saving in the other. That's why your neighbour's success story proves so little.

### What moves the number

**ADA:** Three things change the result.

Licences and hosting. We left them out, so add them, or do the whole sum in money.

A platform that another team already runs. Your share of the fixed cost may be close to zero, and the break-even point falls sharply.

And easy interfaces. A simple file each night may cost one day a year. Don't count it as six, just because it makes the sum prettier.

## Part 6 (193 words, about 1.3 min)

### Nine interfaces, one proposal

**ADA:** Let's decide something. An invented organisation has nine interfaces around Maximo, and no platform. A supplier proposes one, for all nine.

The team marks the five jobs. Six interfaces need none of them. Three do. One event goes to four receivers. One interface combines data from two systems. And one partner speaks an unusual protocol.

All nine on a platform would take fifty-eight days a year. All nine direct, fifty-four. So the proposal loses, but only just. The better argument is that six of the nine would gain nothing.

So they mix. Six stay direct: thirty-six days. The company's cloud team already runs Logic Apps, so it hosts the other three: six days, plus a share of the platform. If that share stays below twelve days, the mixed answer wins.

**CHALLENGER:** Isn't it cleaner to have everything in one place?

**ADA:** It looks cleaner. In another invented story, a team moved every interface to its new platform. Two years later, most flows still passed the message on, unchanged. They had bought a very expensive corridor.

Move an interface only when it needs a job that Maximo shouldn't do. And write that job in the design.

## Part 7 (97 words, about 0.6 min)

### Three rules, if you choose one

**ADA:** If you do choose a platform, keep three rules.

One place for mapping. If you translate in Maximo, and then again outside, every investigation takes twice the work.

One owner for errors. Maximo has an error screen, and so does the platform. Write down which one starts the call to a person.

And one key for each partner. With a single shared key, everybody behind the platform looks like the same user, and Maximo no longer knows who's calling.

Before you sign, check one more page: how your vendor counts users. Middleware can change that number too.

## Part 8 (170 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, take a sheet of paper. List your interfaces, and mark the five jobs next to each. It may take an hour, and it's the most useful hour in the whole project.

Then put your own four numbers into the sum. How many interfaces you have. The days for one direct, and for one on a platform. And the days to run the platform. The article has a few lines of Python that do the arithmetic.

Finally, record the choice, with the number that would make you think again. "We review this when we pass ten interfaces." That's a good sentence. In two years, somebody will thank you for it.

### Close

**ADA:** So, do you need middleware for Maximo? Sometimes, yes. Just make it apply for the job.

The comparison, the calculation and the vendors' pages are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The figures were invented and leave out licences, and the sources were checked in December 2026. Confirm versions, limits and licences with each vendor.
