---
title: MAS92 Sizing from Users to Nodes, scene cues v4 (rewrite 22 Dec 2026)
clearance: public
engine: renderer/v3 (cues_v3_plan.py -> director.py -> gate_v3.py)
series_position: "after Choosing the Maximo Database on AWS"
next_title: "Sizing Maximo Application Suite 9.2 on AWS: Storage, IOPS, Quotas and Cost"
families: "addendum 22 Dec: every scene tagged family=drawn|photo|slide; photo scenes carry query and fallback"
---

# Sizing Maximo Application Suite 9.2: From Users to Nodes

**Series:** Moving to Maximo Application Suite 9.2. **Presenter:** Mark (AI-generated presenter, labelled on screen). **Challenger:** placeholder voice "Challenger" (no name, no face).
**Format:** long, 16:9 1920x1080, target 13:30 including the 20 s end card. Worked example on Azure; the method is cloud-neutral.
**Own look:** opening = six old server icons labelled "6 × 8 cores" dissolve into a cloud of pods. Hero diagram = a calculation waterfall: named users, peak concurrent, pods, cores, nodes, nodes after zone loss. Signature device = an on-screen calculator card where every multiplication appears; the voice says rounded numbers only. Motif: graph-paper grid. No episode numbers on screen.
**Palette:** Maximo blue #1F5FBF, Azure outline #0078D4, amber #E0A100 for headroom, red #C62828 for limits, green #2E7D32, navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono.
**Asset policy:** Pexels, Pixabay or Unsplash only; no logos, no recognisable people. Estate synthetic, tagged "Synthetic example: planning values".
**Numbers rule:** exact figures on screen; spoken figures rounded; no decimals read aloud.

---

## 0. Hook

### Part 1: Hook, measuring, users to pods
[[T01 hook_burst | id=G01 | family=photo | text="6 × 8 cores = what was bought" | broll="Slow push past an old server rack with dusty front panels, warm light, no logos" | kw="old server rack close; legacy servers dusty" | query="old server rack dusty front panels" | fallback="drawn illustration: six server boxes dissolving into small hexagons" | src="Pexels video" | motion="six server icons labelled '8 cores' line up; a multiplication '6 × 8 = 48' types in; the servers dissolve into dozens of pods drifting upwards" | beats=0.5;3.1;5.8;8.4 | sfx=whoosh]]
**MARK:** Six servers with eight cores each tells you what was bought ten years ago. It tells you nothing about what Maximo needs now.
[[T02 presenter | id=G02 | family=drawn | slot=[MARK ON SCREEN] | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Every multiplication on screen" | motion="name card slides in; AI label top right; graph-paper grid behind" | beats=0.5;3.8;7.1;10.4]]
I'm Mark, an AI-generated presenter. In this video we size Maximo Application Suite 9.2 from real measurements, and every multiplication goes on screen, so you can check it.
[[TS title_slide | id=G03 | family=slide | text="Sizing Maximo Application Suite 9.2: From Users to Nodes" | series="Moving to Maximo Application Suite 9.2" | subtitle="Measure, convert, place, survive a zone" | motion="title builds over a calculator card; digits roll" | beats=0.6;1.6]]
Measure, convert, place, and survive the loss of a zone.
[[T14 timeline | id=G04 | family=slide | text="What you will get" | steps="Measure the right thing; Users to pods; The foundation nobody counts; Pods to nodes; Lose a zone; Headroom is not growth; Network and storage; Prove it" | motion="roadmap line draws; eight milestones pop as named" | beats=0.8;2.7;4.7;6.6;8.6;10.5;12.5;14.4]]
We measure the right thing, turn users into pods, add the foundation nobody counts, place pods on nodes, lose a zone on purpose, separate headroom from growth, check network and storage, and prove it with a load test.

---

## 1. Measure the right thing

[[CW chapter_wipe | id=G05 | family=drawn | text="Measure the right thing" | hold=0.5 | sfx=whoosh | motion="0.6 s graph-paper wipe"]]
[[T08 metric | id=G06 | family=drawn | text="Named users vs peak concurrent" | motion="two counters: 'named users 2,000' ticks up and fades to grey; 'peak concurrent users 520' ticks up in blue; caption 'Synthetic example: planning values'" | beats=0.8;4.5;8.2;11.9;15.6 | illustrative=true | sfx=tick]]
Start with the right number. Our synthetic estate has two thousand named users. That is a licensing number. What sizing needs is peak concurrent users: the most people logged in at the same moment. Here it is five hundred and twenty.
[[T09 chart | id=G07 | family=drawn | text="Four weeks, 15-minute samples" | motion="line chart of concurrent sessions over four weeks; weekday humps; the month-end peak at 520 highlighted with a red marker; an hourly-average line overlays and flattens the peak to 410" | beats=1.0;4.6;8.2;11.9;15.5;19.1;22.7;26.3;29.9;33.6;37.2;40.8 | illustrative=true | sfx=tick]]
Measure for at least four weeks, including a month-end, at fifteen-minute intervals or finer. Hourly averages lie: in this example, the hourly average shows about four hundred and ten, while the real peak is five hundred and twenty. Size on the average and month-end will find you. Look at the shape too: a sharp spike at nine on Monday morning behaves differently from a plateau that lasts all of month-end week, and the plateau is the one that decides capacity. Where does the number come from? Maximo records logins, so a query that counts active sessions in each fifteen-minute slot gives you the curve.
[[PH photo | id=G07p0 | family=photo | text="Peaks, not averages" | photo="Full-bleed real photo: busy train station concourse blurred; no identifiable faces, no logos" | kw="busy train station concourse blurred" | query="busy train station concourse blurred" | fallback="drawn illustration: crowd blur" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.2;7.6]]
If login tracking was never switched on, switch it on now; four weeks of real data beats any rule of thumb.
[[KT kinetic | id=G07b | family=drawn | text="Fifteen minutes, not one hour." | motion="an hourly bar splits into four quarter-hour bars; the tallest one glows red" | sfx=tick | beats=0.8;4.6;8.4]]
Keep the fifteen-minute view all the way through the plan. Every average you take from here on hides the peak a little more.
[[PH photo | id=G08 | family=photo | text="Who are the heavy users?" | photo="Full-bleed: planner's desk with two monitors showing blurred schedules, back of chair, no face" | kw="planner desk two monitors back view; scheduling desk office" | query="planner desk two monitors back view" | fallback="drawn illustration: a desk with a Gantt chart on screen" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.3;7.8;11.3;14.8;18.4;21.9;25.4;28.9;32.4]]
Then split the peak by how people work. Planners and schedulers living in large work order lists and the scheduling tools load the system far more than someone approving a purchase requisition. In our estate, one hundred and twenty of the five hundred and twenty are heavy users. If your users span time zones, measure per region too. A morning peak in one country can land on top of an afternoon peak in another, and the combined curve is what the cluster sees.
[[T15 challenger | id=G09 | family=drawn | who=[CHALLENGER] | text="Can't we use the licence report?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=0.8;4.0]]
**[CHALLENGER]:** We already have a licence usage report. Can't we size from that?
[[KT kinetic | id=G10 | family=drawn | text="Licences count people. Sizing counts sessions." | motion="person icons convert to session bars; words punch in" | sfx=tick | beats=0.8;5.2;9.6]]
**MARK:** It is a useful cross-check, not an input. Licences count people. Sizing counts sessions at the same moment, and only your own system's logs show that.

---

## 2. Users to pods

[[CW chapter_wipe | id=G11 | family=drawn | text="Users to pods" | hold=0.5 | sfx=whoosh | motion="0.6 s graph-paper wipe"]]
[[T07 comparison | id=G12 | family=slide | pip=Mark | text="IBM's guidance per UI pod" | cols="Workload; Users per Manage UI pod" | rows="Typical use / 50 to 75; Heavy work order or scheduling use / 30 to 40" | motion="two rows slide in; the lower end of each range highlights: 'plan at the low end'; Mark PiP lower right" | beats=1.0;4.3;7.6;10.9;14.2;17.6;20.9;24.2;27.5;30.8]]
IBM's published performance guidance gives a starting point: fifty to seventy-five users per Manage UI pod for typical work, and thirty to forty for heavy work order or scheduling use. Plan at the low end of each range until your own load test says otherwise. Your customisations matter here. Heavy automation scripts on save, large custom lists and complex start centres all push the real number down, which is one more reason the load test has the final word.
[[T12 code | id=G13 | family=slide | text="The calculator card" | lang=text | motion="lines type in one at a time; results right-aligned; final line boxed" | beats=1.0;4.6;8.1;11.7;15.2;18.8 | label="Synthetic example: planning values"]]
So: four hundred typical users divided by fifty is eight pods. One hundred and twenty heavy users divided by thirty is four pods. Twelve UI pods carry the peak. Add one more, so a pod can restart or a node can drain without anyone noticing, and you have thirteen.
[[T04 architecture | id=G14 | family=drawn | text="One blended number hides four workloads" | motion="a single 'Manage' block splits into four bundles: UI 13 pods, cron 2, integration 2, report 2; a crossed-out 'blended number' tag falls away" | beats=1.0;4.4;7.8;11.1;14.5;17.9;21.3;24.7;28.0;31.4;34.8]]
Then size each bundle from its own baseline, never from one blended number. The cron bundle runs scheduled work, the integration bundle carries queues and web services, and the report bundle takes BIRT off the data-entry pods. In this estate that is two pods each, from the old servers' measured load, not from a guess. The integration bundle follows message volumes at the busiest hour, not user counts, and the report bundle follows how many heavy reports run at the same time, which the report usage log already records.
[[T08 metric | id=G15 | family=drawn | text="19 Manage pods → 38 cores, 152 GB" | motion="pod counter 19; multiplication cards flip: 19 × 2 cores = 38; 19 × 8 GB = 152 GB" | beats=0.8;4.4;8.0;11.6;15.2 | illustrative=true | sfx=tick]]
Nineteen Manage pods in total. Our planning assumption is two cores and eight gigabytes per pod at peak, which a load test must confirm. That gives thirty-eight cores and about one hundred and fifty gigabytes of memory for Manage alone.

---

## 3. The foundation nobody counts

### Part 2: Foundation, nodes and zones
[[CW chapter_wipe | id=G16 | family=drawn | text="The foundation nobody counts" | hold=0.5 | sfx=whoosh | motion="0.6 s graph-paper wipe"]]
[[PH photo | id=G17 | family=photo | text="Before the first user logs in" | photo="Full-bleed: building foundations and rebar on a construction site, overcast, no people" | kw="building foundation rebar construction; concrete foundations site" | query="building foundation rebar construction site" | fallback="drawn illustration: a foundation slab under a small house" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.7;8.5;12.4]]
Now the part most first estimates forget: the suite's own foundation, which runs before the first user logs in. The suite core, its identity and licence services, MongoDB, the operators, monitoring and logging.
[[T09 chart | id=G18 | family=drawn | text="Node budget: what the cores are for" | motion="stacked bar builds: foundation 20 cores (grey), Manage 38 cores (blue), headroom 15 cores (amber); a label 'Core: about 13 vCPU, Microsoft' points at the foundation" | beats=1.0;4.5;7.9;11.4;14.8;18.3;21.8;25.2;28.7;32.2;35.6;39.1;42.5;46.0;49.5;52.9;56.4 | illustrative=true | sfx=tick]]
Microsoft's guidance puts the suite core alone at about thirteen virtual CPUs for a standard base install. Add the dependencies and our planning figure for the foundation is twenty cores and sixty-four gigabytes. With Manage, that is fifty-eight cores and about two hundred and twenty gigabytes of work. IBM also publishes a sizing calculator. Use it as a cross-check against your own arithmetic; when the two disagree by a lot, one of the inputs is wrong, and finding which one is the most useful hour of the whole exercise. The database is deliberately outside this budget. If it runs on its own virtual machines or a managed service, size it separately from its measured load. If DB2 Warehouse runs inside the cluster, IBM's guidance says each instance needs at least six cores and eighteen gigabytes, so add it to the node budget explicitly.
[[KT kinetic | id=G19 | family=drawn | text="Headroom: 25% for peaks inside the day." | motion="an amber block slides on top of the bar; '+25%' stamps" | sfx=tick | beats=0.8;5.0;9.2]]
Add a quarter for headroom, for the spikes inside a busy hour, and the requirement becomes about seventy-three cores and two hundred and seventy gigabytes.

---

## 4. Pods to nodes

[[CW chapter_wipe | id=G20 | family=drawn | text="Pods to nodes" | hold=0.5 | sfx=whoosh | motion="0.6 s graph-paper wipe"]]
[[T06 matrix | id=G21 | family=slide | text="One worker size, checked both ways" | cols="Per node; Needed; Nodes" | rows="Cores: 14 usable of 16 / 73 / 6 (5.2 rounded up); Memory: 56 GB usable of 64 / 270 GB / 5 (4.8 rounded up); Answer / the larger / 6 nodes" | motion="grid builds; each division animates; the larger result glows" | beats=1.0;4.6;8.1;11.7;15.3;18.8;22.4 | illustrative=true]]
Pick one worker size and check it both ways. Microsoft recommends current-generation general-purpose sizes such as the version six D series. Check that the size you pick is offered in all three zones of your region, and that your subscription quota covers it, before the design is signed. Take a sixteen-core, sixty-four-gigabyte node, and plan on about fourteen cores and fifty-six gigabytes usable after the system's own reservations. Seventy-three cores need six nodes. Two hundred and seventy gigabytes need five. The larger answer wins: six.
[[BR broll | id=G22 | family=photo | text="Bigger nodes, fewer nodes?" | broll="Slow pan across rack servers with blue LEDs, shallow depth of field" | kw="rack servers blue leds pan; server front leds" | query="rack servers blue LEDs slow pan" | fallback="drawn illustration: big and small node boxes on a scale" | src="Pexels video" | motion="slow pan; caption lower left" | beats=0.8;4.1;7.5;10.8;14.2;17.5;20.9;24.2;27.6]]
Why not three very large nodes instead? Because a node is also the unit you lose. Bigger nodes mean each failure or maintenance drain moves more pods at once. Medium nodes, more of them, usually make the arithmetic of failure kinder. Some teams also separate node pools: one for Manage, one for the suite's foundation, and infrastructure nodes for logging and monitoring, so a noisy neighbour cannot starve the user-facing pods.
[[T11 pitfall | id=G23 | family=drawn | text="Overcommitted limits at month-end" | fix="Fix: keep limit overcommit under 300% per node" | motion="node gauge: requests at 80%, limits at 410%; month-end pods burst; memory kills flash; card flips to the fix" | beats=0.8;4.2;7.6;11.0;14.4]]
One more check from IBM's guidance: pods are scheduled on their requests, but they can burst to their limits.
[[PH photo | id=G23p1 | family=photo | text="Month-end changes everything" | photo="Full-bleed real photo: calendar month end; no identifiable faces, no logos" | kw="calendar month end" | query="calendar month end" | fallback="drawn illustration: calendar page" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;3.8;6.8]]
Keep the sum of limits on a node below three times its capacity, or month-end turns into memory kills.
[[KT kinetic | id=G23b | family=drawn | text="Request 1 core. Limit 6." | motion="a pod outline shows a small request box inside a large limit box; several pods burst together and overflow a node" | sfx=tick | beats=0.8;4.1;7.4;10.7;14.0]]
For reference, IBM lists each additional Manage pod at a request of one core and two gigabytes, with a limit of six cores and ten gigabytes. The gap between those numbers is exactly why limits need watching.

---

## 5. Lose a zone

[[CW chapter_wipe | id=G24 | family=drawn | text="Lose a zone" | hold=0.5 | sfx=whoosh | motion="0.6 s graph-paper wipe"]]
[[T04 architecture | id=G25 | family=drawn | text="Six nodes, three zones, one failure" | motion="three zone columns with two nodes each; zone 3 greys out; its pods try to move to zones 1 and 2; four nodes overflow in red" | beats=1.0;4.4;7.8;11.2]]
Now break it on purpose. Six nodes spread across three availability zones is two per zone. Lose one zone and four nodes remain: two thirds of what the peak needs.
[[PH photo | id=G25p0 | family=photo | text="Users become pods" | photo="Full-bleed real photo: warehouse parcels sorting conveyor; no identifiable faces, no logos" | kw="warehouse parcels sorting conveyor" | query="warehouse parcels sorting conveyor" | fallback="drawn illustration: parcels on a conveyor (engine plate, same caption)" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
At month-end, that is an outage with extra steps.
[[T08 metric | id=G26 | family=drawn | text="6 needed in 2 zones → 3 per zone → 9 nodes" | motion="counter: 6 nodes must fit in 2 zones = 3 per zone; × 3 zones = 9; the zone-loss animation replays with 9 nodes and all pods find room in green" | beats=0.8;4.5;8.2;11.9;15.6;19.3;23.0;26.7;30.4 | illustrative=true | sfx=tick]]
The fix is simple arithmetic. If six nodes must survive in two zones, each zone needs three. Three zones times three is nine nodes. Replay the failure: every pod finds room. That is also comfortably above Microsoft's minimum of two workers per zone. The same spare capacity pays for planned work too. Every cluster upgrade drains nodes one at a time, and a design that survives a zone loss survives a rolling upgrade at month-end without anyone noticing.
[[T15 challenger | id=G27 | family=drawn | who=[CHALLENGER] | text="Nine nodes for a load that fits on six?" | motion="question card slides in from the left; words appear with the voice; music dips" | beats=0.8;5.6]]
**[CHALLENGER]:** Nine nodes for a load that fits on six? That is half again on the bill.
[[PH photo | id=G28 | family=photo | text="Insurance you can count" | photo="Full-bleed: spare tyre in a car boot, close, soft light, no brand" | kw="spare tyre car boot; spare wheel trunk" | query="spare tyre car boot close" | fallback="drawn illustration: a spare wheel beside three wheels" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.5;10.9;14.2;17.6;21.0;24.3;27.7;31.0;34.4]]
**MARK:** It is, and it is a business decision, not a technical one. Nine nodes keep month-end running through a zone failure. Six nodes are cheaper and accept a degraded service until the zone returns. Write down which one the business chose, with the cost of each. Put both numbers in front of the sponsor: the extra monthly cost of three nodes, and the cost of a degraded month-end. Most sponsors choose quickly once they see them side by side, and the decision stops being an argument between engineers.

---

## 6. Headroom is not growth

### Part 3: Growth, network, storage, proof and close
[[CW chapter_wipe | id=G29 | family=drawn | text="Headroom is not growth" | hold=0.5 | sfx=whoosh | motion="0.6 s graph-paper wipe"]]
[[T09 chart | id=G30 | family=drawn | text="Growth, year by year (synthetic)" | motion="column chart of peak concurrent users: year 0 520, year 1 570, year 2 630, year 3 690; a dashed capacity line at the UI pod limit; year 3 crosses it in red" | beats=1.0;4.3;7.6;10.9;14.2;17.5;20.8 | illustrative=true | sfx=tick]]
Headroom covers peaks inside a day. Growth is different: more users, more sites, more data over the years. Keep them separate. If peak users grow by about ten per cent a year, this estate passes six hundred and eighty by year three, and needs about five more UI pods, because heavy users grow too.
[[T13 checklist | id=G31 | family=slide | text="The ceiling register" | items="UI pods per node at peak; Node count per zone; Database edition core and memory limits; Subnet address space; Storage performance per volume" | motion="items tick; each gets a 'reached in year N' chip; one turns red 'year 3'" | sfx=tick | beats=0.8;4.6;8.3;12.1;15.8;19.6]]
So keep a ceiling register: every limit you will hit as the estate grows, with the year you expect to hit it. Database edition limits on cores and memory, subnet size, storage performance per volume. A ceiling you know about is a budget line. A ceiling you discover is an incident.
[[KT kinetic | id=G31b | family=drawn | text="Non-production is not free." | motion="production cluster icon; four smaller clusters appear beside it: test, training, rehearsal, development; a total counter climbs" | sfx=tick | beats=0.8;4.1;7.3;10.6;13.9;17.1;20.4]]
And size non-production on purpose. Test, training, development and the rehearsal environments for the upgrade all need clusters, and rehearsals need a production-sized database to give honest timings. A common pattern is one shared non-production cluster, sized at about half of production, plus a temporary full-size rehearsal environment that you delete after go-live.

---

## 7. Network and storage

[[CW chapter_wipe | id=G32 | family=drawn | text="Network and storage" | hold=0.5 | sfx=whoosh | motion="0.6 s graph-paper wipe"]]
[[T04 architecture | id=G33 | family=drawn | text="Addresses run out before cores do" | motion="a /16 virtual network fills like Tetris: control-plane /24, workers /24, private endpoints /27, bastion /26; a separate pod range block of /21 drops in for an alternate network plug-in" | beats=1.0;4.3;7.6;10.9;14.2;17.6;20.9;24.2;27.5;30.8]]
Two things run out before cores do. The first is addresses. The suite with standard applications deploys more than eight hundred pods. Microsoft suggests a large virtual network where possible, at least a slash twenty-four for workers and for the control plane, and around a slash twenty-one if you use an alternate network plug-in that gives pods addresses from your range. Tell the network team early. Address ranges are among the hardest things to change after the cluster exists.
[[PH photo | id=G34 | family=photo | text="Disks for builds, not just data" | photo="Full-bleed: close-up of solid-state drives in a tray, cool light" | kw="solid state drives tray; ssd close up" | query="solid state drives tray close up" | fallback="drawn illustration: a stack of disks with a 300 GB tag" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.5;8.2;11.8;15.5;19.2]]
The second is storage. IBM recommends at least three hundred gigabytes of disk per worker node, because the suite builds application images on the workers. Size the database storage from measured operations per second at month-end, not from gigabytes, and remember the virtual machine cap from the Azure database video.

---

## 8. Prove it

[[CW chapter_wipe | id=G35 | family=drawn | text="Prove it" | hold=0.5 | sfx=whoosh | motion="0.6 s graph-paper wipe"]]
[[T12 code_diff | id=G36 | family=slide | text="Plan vs measured" | lang=text | motion="two columns: planned per-pod cores 2.0 vs measured 1.6; users per heavy pod 30 vs 34; nodes 9 vs 9; differences highlight green or amber" | beats=1.0;4.6;8.2;11.9;15.5;19.1;22.7;26.4;30.0 | label="Synthetic example: planning values"]]
Every number so far is a plan. A load test turns it into evidence. Script the real month-end journeys: planners on large lists, technicians closing work orders, reports running, integrations flowing. Run them at the measured peak plus headroom, on the target, with a production-sized database. Ramp the load in steps, hold each step long enough to see memory settle, include realistic think time between clicks, and record response times per journey, not one average for everything.
[[KT kinetic | id=G37 | family=drawn | text="Adjust the plan, not the story." | motion="planned numbers slide to measured numbers; words punch in" | sfx=tick | beats=0.8;4.8;8.8;12.8]]
Then adjust the plan to what you measured, in both directions. If pods carry more users than planned, keep the spare capacity for growth. If fewer, fix it now, not on the first month-end.

---

## 9. Close

[[CW chapter_wipe | id=G38 | family=drawn | text="Close" | hold=0.5 | sfx=whoosh | motion="0.6 s graph-paper wipe"]]
[[T09 chart | id=G39 | family=drawn | text="The whole waterfall" | motion="waterfall replays: 2,000 named → 520 peak → 19 pods → 58 cores + headroom 73 → 6 nodes → 9 nodes after zone loss" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | illustrative=true | sfx=tick]]
Here is the whole waterfall.
[[PH photo | id=G39p1 | family=photo | text="Arithmetic you can check" | photo="Full-bleed real photo: hand calculator notebook numbers close; no identifiable faces, no logos" | kw="hand calculator notebook numbers close" | query="hand calculator notebook numbers close" | fallback="drawn illustration: calculator and notebook (engine plate, same caption)" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.0;7.2;10.4;13.6;16.8]]
Two thousand named users, five hundred and twenty at peak, nineteen pods, about seventy-three cores with headroom, six nodes, and nine to survive a zone. Every step is a multiplication or a division you can check, and every assumption is written next to it.
[[T03 pip | id=G40 | family=drawn | pip=Mark | main="recap list builds: measure peaks, size per bundle, count the foundation, survive a zone; metro line returns with the next station 'Sizing on AWS' pulsing" | text="Next: sizing on AWS, storage, IOPS, quotas and cost" | motion="Mark PiP lower right; recap builds; next station pulses" | beats=1.0;4.5;8.0;11.5;15.1;18.6;22.1;25.6]]
**MARK:** Measure peaks, size per bundle, count the foundation, and survive a zone. The sizing workbook is on scaitechs.com. Next, the same estate on AWS, where storage thresholds, account quotas and the pricing model change the answer as much as the cores do.
[[EC end_card | id=G41 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Next: Sizing Maximo Application Suite 9.2 on AWS" | pointers="Playlist: Moving to Maximo Application Suite 9.2; sizing workbook on scaitechs.com" | disclaimer="General information only, not professional advice. All figures are synthetic planning values. Validate with vendor documentation, IBM's sizing tools and your own load tests. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; next tile pulses" | beats=1.5;3.0]]
**MARK:** Thanks for watching. Every figure was a synthetic planning value and I am AI-generated, so validate with IBM's guidance and your own load tests.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  G04:
    milestones: ["Measure", "Users to pods", "Foundation", "Pods to nodes", "Lose a zone", "Headroom vs growth", "Network and storage", "Prove it"]
  G06:
    counters:
      - {label: "Named users", value: 2000, colour: slate}
      - {label: "Peak concurrent users", value: 520, colour: blue}
  G07:
    illustrative: true
    peak_15min: 520
    hourly_average_at_peak: 410
  G13:
    code: |
      Typical users   400 / 50 per pod  =  8 pods
      Heavy users     120 / 30 per pod  =  4 pods
      UI pods at peak                   = 12
      + 1 for restarts and drains       = 13 UI pods
      Cron 2 + Integration 2 + Report 2 =  6
      Manage pods total                 = 19
  G15:
    counters:
      - {label: "Manage pods", value: 19}
      - {label: "Cores (19 x 2)", value: 38}
      - {label: "Memory GB (19 x 8)", value: 152}
  G18:
    illustrative: true
    segments: {"Foundation (core ~13 vCPU + dependencies)": 20, "Manage": 38, "Headroom 25%": 15}
    memory_gb: {"Foundation": 64, "Manage": 152, "Headroom": 54}
  G21:
    columns: ["Per node", "Needed", "Nodes"]
    rows:
      - ["Cores: 14 usable of 16", "73 (58 x 1.25 = 72.5)", "73 / 14 = 5.2 -> 6"]
      - ["Memory: 56 GB usable of 64", "270 GB (216 x 1.25)", "270 / 56 = 4.8 -> 5"]
      - ["Answer", "the larger", "6 nodes"]
  G26:
    counters:
      - {label: "Nodes needed after losing a zone", value: 6}
      - {label: "Per zone (6 / 2)", value: 3}
      - {label: "Total (3 x 3 zones)", value: 9}
  G30:
    illustrative: true
    years: ["Year 0", "Year 1", "Year 2", "Year 3"]
    peak_users: [520, 572, 629, 692]
    extra_ui_pods_year3: "typical 532/50 = 10.6 -> 11; heavy 160/30 = 5.3 -> 6; +1 = 18 UI pods vs 13 today: 5 more"
  G36:
    left: |
      Planned: 2.0 cores per UI pod at peak
      Planned: 30 heavy users per pod
      Planned: 9 nodes
    right: |
      Measured: 1.6 cores per UI pod at peak
      Measured: 34 heavy users per pod
      Measured: 9 nodes (keep; spare covers year 2 growth)
  G39:
    waterfall: [["Named users", 2000], ["Peak concurrent", 520], ["Manage pods", 19], ["Cores incl. headroom", 73], ["Nodes", 6], ["Nodes, zone-loss safe", 9]]
```
