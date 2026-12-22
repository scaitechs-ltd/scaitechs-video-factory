---
title: MAS92 Where It Runs, scene cues v4 (rewrite 22 Dec 2026)
clearance: public
families: "addendum 22 Dec: every scene tagged family=drawn|photo|slide; photo scenes carry query and fallback"
engine: renderer/v3 (cues_v3_plan.py -> director.py -> gate_v3.py)
series_position: "after OpenShift for Maximo Administrators; before the two database episodes"
next_title: "Choosing the Maximo Database on Azure"
---

# Where Should Maximo Application Suite 9.2 Run? Self-Managed, ARO, ROSA or as a Service

**Series:** Moving to Maximo Application Suite 9.2. **Presenter:** Mark (AI-generated presenter, labelled on screen). **Challenger:** placeholder voice "Challenger" (no name, no face).
**Format:** long, 16:9 1920x1080, target 13:30 including the 20 s end card.
**Own look:** opening = a single horizontal "responsibility line" that slides across a stack of layers (hardware to Maximo configuration), stopping at different heights for each option. Hero diagram = that responsibility stack, five columns. Signature device = a live weighted matrix where one weight slider moves and the winner changes. Motif: horizon line. No episode numbers on screen; no H1-H5 labels anywhere.
**Palette:** Maximo blue #1F5FBF, Azure outline #0078D4, AWS outline #FF9900 (outlines only, no logos), amber #E0A100, green #2E7D32, navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono.
**Asset policy:** Pexels, Pixabay or Unsplash only; no logos, no recognisable people. Organisations synthetic, tagged "Synthetic example". Scores tagged "Synthetic weights: use your own".

---

## 0. Hook

### Part 1: Hook and the options
[[T01 hook_burst | id=P01 | family=photo | text="Managed OpenShift ≠ managed Maximo" | broll="Slow aerial over a city at dusk with a clear horizon line" | kw="city dusk aerial horizon; skyline drone dusk" | src="Pexels video" | motion="a stack of eight layers draws; a bright horizontal line slides up the stack and stops below 'Maximo Application Suite'; the layers above it stay amber: 'still yours'" | beats=0.5;3.0;5.5;8.0 | sfx=whoosh | query="city dusk aerial horizon" | fallback="drawn illustration: Managed OpenShift ≠ managed Maximo (engine plate, same caption)"]]
**MARK:** A managed OpenShift is not a managed Maximo. That one line decides who gets the phone call at three in the morning.
[[T02 presenter | id=P02 | family=drawn | slot=[MARK ON SCREEN] | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Draw the line before you compare prices" | motion="name card slides in; AI label top right; horizon line behind" | beats=0.5;3.8;7.1;10.4]]
I'm Mark, an AI-generated presenter. In this video we choose where Maximo Application Suite 9.2 should run, and we draw that responsibility line before anybody compares a price.
[[TS title_slide | id=P03 | family=slide | text="Where Should Maximo Application Suite 9.2 Run?" | series="Moving to Maximo Application Suite 9.2" | subtitle="Self-managed, ARO, ROSA or as a service" | motion="four option tiles slide in under the title" | beats=0.6;1.6]]
Self-managed, a managed OpenShift service, or the suite as a service.
[[T14 timeline | id=P04 | family=slide | text="What you will get" | steps="Two decisions, not one; Four places to run; Where the line falls; Constraints first; Scoring you can show; Bad reasons; Two regions; Questions to ask" | motion="roadmap line draws; eight milestones pop as named" | beats=0.8;3.4;5.9;8.5;11.1;13.7;16.2;18.8]]
We split the decision in two, look at four places to run, show where the line falls for each, apply constraints before scores, score with arithmetic you can show a steering group, retire the bad reasons, look at two regions, and finish with the questions to put in writing.

---

## 1. Two decisions, not one

[[CW chapter_wipe | id=P05 | family=drawn | text="Two decisions, not one" | hold=0.5 | sfx=whoosh | motion="0.6 s horizon-line wipe"]]
[[PH photo | id=P06h0 | family=photo | text="Different landlords, same house" | photo="Full-bleed real photo: apartment buildings facades; no identifiable faces, no logos" | kw="apartment buildings facades" | query="apartment buildings facades" | fallback="drawn illustration: building facades" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
Most platform debates mix two decisions.
[[T07 comparison | id=P06 | family=slide | pip=Mark | text="Two decisions, scored separately" | cols="Where OpenShift runs; Which database engine" | rows="Costs / its own costs; Risks / its own risks; Owners / platform team / DBA team" | motion="two columns slide in; a 'combine' arrow draws underneath after both fill; Mark PiP lower right" | beats=1.0;4.6;8.1;11.7;15.2;18.8]]
Where does OpenShift run, and which database engine sits underneath Maximo Manage? They have different costs, different risks and usually different owners. Score them separately, then combine. This video takes the platform. The next two take the database, on Azure and on AWS.
[[KT kinetic | id=P07 | family=drawn | text="The upgrade keeps your engine." | motion="ORACLE and SQL SERVER chips stay in place as an 'upgrade' arrow passes over them" | sfx=tick | beats=0.8;5.2;9.6]]
One constraint links them. The upgrade keeps your database engine, so if you want DB2, that is a project with its own timing, decided by discovery.
[[PH photo | id=P08 | family=photo | text="Same suite, different landlords" | photo="Full-bleed: row of different houses on one street, varied architecture, no people" | kw="row of houses different styles; street houses facades" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.3;7.7;11.2;14.7;18.1;21.6 | query="row of houses different styles" | fallback="drawn illustration: Same suite, different landlords (engine plate, same caption)"]]
The suite itself is the same software wherever it runs. What changes is who looks after which layer, and what you are allowed to change. That is also why moving between options later is possible: the suite, its data and its configuration travel, as long as you kept your custom resources and your customisations in order.

---

## 2. Four places to run

[[CW chapter_wipe | id=P09 | family=drawn | text="Four places to run" | hold=0.5 | sfx=whoosh | motion="0.6 s horizon-line wipe"]]
[[T04 architecture | id=P10 | family=drawn | text="Four options" | motion="four columns build one by one: 'Self-managed, your data centre'; 'Self-managed, cloud VMs'; 'Managed OpenShift: ARO on Azure, ROSA on AWS'; 'Maximo Application Suite as a Service'; each column gets an icon and a one-line description" | beats=1.0;4.5;8.0;11.4;14.9;18.4]]
There are four places to run. Self-managed OpenShift in your own data centre. Self-managed OpenShift on cloud virtual machines. A managed OpenShift service: Azure Red Hat OpenShift, or Red Hat OpenShift Service on AWS. And Maximo Application Suite as a Service, where IBM runs the suite for you.
[[BR broll | id=P11 | family=photo | text="Self-managed: every layer is yours" | broll="Technician's gloved hands inserting a server into a rack, close-up, no logos" | kw="server rack install hands; data centre technician gloves" | src="Pexels video" | motion="slow push; caption lower left" | beats=0.8;4.5;8.2;11.9;15.7;19.4;23.1;26.8 | query="server rack install hands" | fallback="drawn illustration: Self-managed: every layer is yours (engine plate, same caption)"]]
Self-managed gives you full control and full responsibility: the machines, the cluster, its upgrades, its certificates, its monitoring, and everything above. It suits organisations with a strong platform team, strict data residency, or an existing OpenShift estate. In your own data centre that also means hardware refresh cycles, and a storage layer that can serve both single-writer and shared volumes, often OpenShift Data Foundation, which needs its own nodes.
[[PH photo | id=P12 | family=photo | text="Managed OpenShift: the cluster is shared work" | photo="Full-bleed: two people's hands passing a toolbox across a workbench, faces out of frame" | kw="hands passing toolbox; workshop handover hands" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.5;10.9;14.2;17.6 | query="hands passing toolbox" | fallback="drawn illustration: Managed OpenShift: the cluster is shared work (engine plate, same caption)"]]
A managed OpenShift service takes the cluster control plane, its infrastructure and its upgrades, jointly operated by the cloud provider and Red Hat. On Azure, Microsoft's own guidance names Azure Red Hat OpenShift as the preferred platform, and self-managed only where it cannot meet a requirement.
[[T04 architecture | id=P12b | family=drawn | text="A managed cluster still needs a network design" | motion="virtual network draws; control-plane subnet and worker subnet blocks appear; private endpoints for the database; a private link back to the corporate network; ingress through the router" | beats=1.0;4.8;8.5;12.3;16.1;19.8;23.6]]
Even a managed cluster needs your network design.
[[PH photo | id=P12bp1 | family=photo | text="Platform teams are people" | photo="Full-bleed real photo: engineers at desks back view office; no identifiable faces, no logos" | kw="engineers at desks back view office" | query="engineers at desks back view office" | fallback="drawn illustration: desks with monitors" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.1;7.3;10.6;13.9;17.1;20.4]]
Microsoft's reference for the suite on Azure suggests a large virtual network where the landing zone allows it, separate subnets of at least a few hundred addresses for the control plane and the workers, private endpoints for databases, and a private connection back to the corporate network for integrations that stay on premises.
[[T15 challenger | id=P13 | family=drawn | who=[CHALLENGER] | text="So managed OpenShift means less work for us?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=0.8;4.8]]
**[CHALLENGER]:** So if we pick a managed OpenShift, most of the operational work goes away?
[[KT kinetic | id=P14 | family=drawn | text="The cluster gets easier. Maximo doesn't." | motion="cluster layer fades to grey 'managed'; Maximo layers above it stay amber" | sfx=tick | beats=0.8;4.4;8.0;11.6]]
**MARK:** The cluster work shrinks, and that is worth real money. The Maximo work does not. Nobody in that service installs the suite, applies its catalog updates, backs up its database, or answers for a failed cron task.
[[PH photo | id=P14b | family=photo | text="Still yours: suite, data, dependencies." | photo="Full-bleed real photo: engineer's hands on a laptop in a server aisle, no face" | kw="engineer laptop server aisle hands" | query="engineer laptop server aisle hands" | fallback="drawn illustration: three amber tiles (suite, database, Kafka and certificates)" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; three amber labels fade in" | beats=0.8;4.9;9.1;13.2]]
The suite's own dependencies stay with you as well: MongoDB, Kafka if you use it, the licence service, certificates for your domain, and the monitoring that tells you Maximo, not just the cluster, is healthy.

---

## 3. Where the line falls

### Part 2: The line, and constraints
[[CW chapter_wipe | id=P15 | family=drawn | text="Where the line falls" | hold=0.5 | sfx=whoosh | motion="0.6 s horizon-line wipe"]]
[[T06 matrix | id=P16 | family=slide | text="Who runs each layer" | cols="Self-managed; Managed OpenShift; As a Service" | rows="Machines and network / you / provider / IBM; Cluster and its upgrades / you / provider and Red Hat / IBM; Operators and suite updates / you / you / IBM; Database and backups / you / you / IBM; Maximo configuration and data / you / you / you" | motion="grid builds; the responsibility line slides across each column at a different height; cells above the line glow amber 'you'" | beats=1.0;4.5;7.9;11.4;14.8;18.3;21.7;25.2;28.6;32.1;35.5;39.0;42.4]]
Here is the line for each option. Self-managed: everything is yours. Managed OpenShift: the machines and cluster move to the provider, but the operators, suite updates, database and backups stay with you. As a service: IBM runs the platform and the suite. In every option, Maximo configuration, data quality and business processes remain yours. On AWS the managed equivalent is Red Hat OpenShift Service on AWS, and Red Hat's own experts publish a walkthrough for running the suite on it.
[[PH photo | id=P16p0 | family=photo | text="Who answers at three in the morning?" | photo="Full-bleed real photo: empty office at night city lights window; no identifiable faces, no logos" | kw="empty office at night city lights window" | query="empty office at night city lights window" | fallback="drawn illustration: night office window (engine plate, same caption)" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.0;7.2;10.4]]
As a service runs on IBM's chosen cloud, and IBM applies updates on its own cadence, so your testing has to follow that cadence instead of setting it.
[[T11 pitfall | id=P17 | family=drawn | text="'As a service' assumed to mean 'no project'" | fix="Fix: list what you may customise, and test your integrations against it" | motion="SaaS tile shows a 'no work' badge; custom Java, direct database readers and file drops appear as red blockers; card flips to the fix" | beats=0.8;4.5;8.2;11.8;15.5;19.2]]
As a service is not a shortcut around the work either. It limits what you can change. Direct database access for outside readers, some kinds of custom Java, and file drops on a server you control all need a different design. Discovery tells you how much of that you have.
[[T09 chart | id=P18 | family=drawn | text="Hours per month on platform work (synthetic)" | motion="three stacked bars: self-managed (cluster 60, suite 40, database 30), managed OpenShift (cluster 15, suite 40, database 30), as a service (cluster 0, suite 5, database 0); the suite and database segments are highlighted in the middle bar" | beats=1.0;4.5;8.0;11.4;14.9;18.4 | illustrative=true | sfx=tick]]
In a synthetic estimate, the managed service cuts cluster effort sharply, but the suite and database effort hardly move. If someone's business case shows all three falling, ask which layer they assumed would disappear, and who will do that work on the day it turns out not to.

---

## 4. Constraints first

[[CW chapter_wipe | id=P19 | family=drawn | text="Constraints first" | hold=0.5 | sfx=whoosh | motion="0.6 s horizon-line wipe"]]
[[T13 checklist | id=P20 | family=slide | text="Pass or fail before any score" | items="Data residency and sovereignty; Network reach to every integration; Supported OpenShift release in your region; Database choice compatible; GPU nodes if you use visual inspection; Skills you have or can hire" | motion="items tick or cross; one option tile greys out when a constraint fails" | sfx=tick | beats=0.8;4.2;7.5;10.9;14.2;17.6;20.9;24.3;27.6]]
Apply constraints before scores, because a constraint is pass or fail. Where must the data live? Can the platform reach every system Maximo integrates with, including the ones on premises? Is an OpenShift release that IBM supports for your suite version available in your region? Does the option support the database you chose? Do you need GPU nodes for visual inspection? And do you have, or can you hire, the skills?
[[KT kinetic | id=P20b | family=drawn | text="Latency is a constraint, not a score." | motion="map with an on-premises site and a cloud region; a latency counter between them ticks to 45 ms; an integration arrow turns amber" | sfx=tick | beats=0.8;4.4;8.0;11.6;15.2;18.8]]
Network reach deserves its own test. Integrations with plant systems, finance and stores often stay on premises, and some of them are chatty. Measure the round trip from the cloud region to each of them, and test the busiest interface at that latency before you call the constraint passed.
[[T08 metric | id=P21 | family=drawn | text="Even releases for production" | motion="release chips 4.18, 4.19, 4.20, 4.21 line up; even ones glow with an 'extended support' tag; one odd release greys out for production" | beats=0.8;4.1;7.4;10.7;14.0 | sfx=tick]]
On the OpenShift release, Microsoft's guidance is to prefer even-numbered releases for production, because those carry extended update support, and to pick one that IBM's compatibility reports list for your suite version and every application you run.
[[PH photo | id=P22 | family=photo | text="Constraints remove options. Scores rank the rest." | photo="Full-bleed: sieve with grains, top-down, warm light" | kw="sieve grains top down; kitchen sieve flour" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.5;8.1;11.8;15.5;19.1;22.8 | query="sieve grains top down" | fallback="drawn illustration: Constraints remove options. Scores rank the rest. (engine plate, same caption)"]]
Constraints remove options. Only the survivors get scored. That order prevents a beautiful scorecard for an option that was never allowed. Write each constraint as a question with a yes or no answer and a named source, such as the data protection officer or the network architect, so nobody can quietly turn a constraint back into a preference later.

---

## 5. Scoring you can show

### Part 3: Scoring, bad reasons, two regions
[[CW chapter_wipe | id=P23 | family=drawn | text="Scoring you can show" | hold=0.5 | sfx=whoosh | motion="0.6 s horizon-line wipe"]]
[[T06 matrix | id=P24 | family=slide | text="Weighted matrix (synthetic weights)" | cols="Weight; Self-managed cloud; Managed OpenShift; As a Service" | rows="Operating effort / 30 / 2 / 4 / 5; Control and customisation / 25 / 5 / 4 / 2; Integration fit / 20 / 4 / 4 / 2; Cost over five years / 15 / 3 / 3 / 3; Exit options / 10 / 4 / 4 / 2" | motion="grid builds; totals count up at the bottom: 3.50, 3.85, 3.05; the middle column glows" | beats=1.0;4.4;7.9;11.3;14.7;18.2;21.6;25.1;28.5;31.9;35.4;38.8 | illustrative=true]]
Now score the survivors, with weights agreed before anyone sees the results. In this synthetic example, five criteria: operating effort, control and customisation, integration fit, cost over five years, and exit options. Each option scores one to five per criterion. Multiply, add, and the managed OpenShift leads with just under four, ahead of self-managed and the service. Cost over five years must include everything: compute, storage, the OpenShift subscription or service fee, network and data transfer, support contracts and, above all, the people. Licences for the suite itself are usually similar across options, so they rarely decide the answer.
[[T09 chart | id=P25 | family=drawn | text="Move one weight, watch the winner" | motion="weight slider for 'Control and customisation' moves from 25 to 40 while 'Operating effort' drops from 30 to 15; bars re-race; self-managed overtakes; slider returns; bars settle back" | beats=1.0;4.6;8.2;11.9;15.5;19.1;22.7;26.4;30.0;33.6 | illustrative=true | sfx=tick]]
Then do the one thing most scorecards hide. Move a weight and watch. Raise control and customisation from twenty-five to forty, taking the weight from operating effort, and self-managed takes the lead. That tells the steering group exactly which belief decides the answer, so they can argue about the belief, not the spreadsheet. Agree the weights in a workshop before anyone sees the options scored, and record who agreed them. Weights chosen after the scores are visible are just a way of writing down a preference.
[[BR broll | id=P26 | family=photo | text="Three organisations, three answers (synthetic)" | broll="Three different office buildings in sequence, exterior, no signage" | kw="office buildings exterior; corporate buildings facade" | src="Pexels video" | motion="three-shot sequence; 'Synthetic example' tag top left" | beats=0.8;4.3;7.9;11.4;14.9;18.4;22.0;25.5;29.0;32.5;36.1;39.6 | query="office buildings exterior" | fallback="drawn illustration: Three organisations, three answers (synthetic) (engine plate, same caption)"]]
Three synthetic organisations show why there is no universal answer. A regional bus operator with a small IT team and a cloud-first policy lands on a managed OpenShift. A manufacturer with strict data residency rules and a strong platform team stays self-managed in its own data centre. A property services firm with light customisation and few integrations chooses the suite as a service. The bus operator weighted operating effort highest because it cannot hire platform engineers. The manufacturer failed two options on residency before scoring began. The property firm had almost nothing that the service would forbid, so control was worth little to it.
[[T09 chart | id=P27 | family=drawn | text="Same method, different winners" | motion="three small bar charts appear side by side, each with a different winning bar highlighted" | beats=1.0;4.7;8.3;12.0;15.6 | illustrative=true | sfx=tick]]
Same method, same criteria, three different winners. That is the method working, not failing. If your scorecard gives the same answer as the vendor's slide for every organisation you try it on, the weights are doing the vendor's work, not yours.

---

## 6. Bad reasons

[[CW chapter_wipe | id=P28 | family=drawn | text="Bad reasons" | hold=0.5 | sfx=whoosh | motion="0.6 s horizon-line wipe"]]
[[T11 pitfall | id=P29 | family=drawn | text="'It comes with our cloud contract'" | fix="Fix: price the whole stack for five years, people included" | motion="'free' tag on a cloud tile peels off to show licence, support and staff costs; card flips to the fix" | beats=0.8;4.6;8.4;12.2;16.0;19.8;23.6]]
Some reasons sound strong and decide badly. "It comes with our cloud contract." The credits may be real, but the people who run the suite are not included.
[[PH photo | id=P29p2 | family=photo | text="Regions are real places" | photo="Full-bleed real photo: aerial city by river; no identifiable faces, no logos" | kw="aerial city by river" | query="aerial city by river" | fallback="drawn illustration: map with two regions" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.7;8.5;12.4]]
Price the whole stack over five years, people first, and include the cost of the skills you will need to hire or train, because those are usually the largest line nobody wrote down.
[[KT kinetic | id=P30 | family=drawn | text="Cloud-first has exceptions. Read them." | motion="a policy document; an 'exceptions' paragraph highlights" | sfx=tick | beats=0.8;4.1;7.5;10.8]]
"We are cloud-first." Read the policy to the end. Most have exceptions for residency, latency and regulated data, and an exception decided early is cheaper than one discovered late.
[[T11 pitfall | id=P31 | family=drawn | text="'We'll take the newest release'" | fix="Fix: a release IBM supports and Red Hat extends" | motion="newest odd-numbered release chip glows; support window bar runs short; card flips to the fix" | beats=0.8;4.3;7.8;11.3;14.8]]
"We will take the newest OpenShift release." Newest is not the same as supported for your suite version, and an odd-numbered release has a shorter support window.
[[PH photo | id=P31p3 | family=photo | text="Price the whole stack" | photo="Full-bleed real photo: calculator spreadsheet printout; no identifiable faces, no logos" | kw="calculator spreadsheet printout" | query="calculator spreadsheet printout" | fallback="drawn illustration: calculator over a sheet" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.0]]
Pick the release from the compatibility reports, not from the release notes.
[[KT kinetic | id=P31b | family=drawn | text="Servers don't lift into containers." | motion="a server icon tries to slide into a container outline and doesn't fit; words punch in" | sfx=tick | beats=0.8;4.5;8.2;11.8;15.5;19.2]]
And "we will just lift and shift our servers to the cloud". That works for Maximo 7.6.1 on cloud virtual machines, which buys time but not support. It does not work for the suite, which only runs on OpenShift. Do not let a lift-and-shift project be mistaken for the upgrade.

---

## 7. Two regions

[[CW chapter_wipe | id=P32 | family=drawn | text="Two regions" | hold=0.5 | sfx=whoosh | motion="0.6 s horizon-line wipe"]]
[[T04 architecture | id=P33 | family=drawn | text="Primary and secondary region" | motion="two regions draw side by side; a global traffic manager sits above; cluster management links both clusters; persistent volumes show a red 'must be migrated' arrow at failover; the database has its own replication arrow" | beats=1.0;4.6;8.3;11.9;15.5;19.2;22.8]]
If the business needs Maximo to survive the loss of a whole region, the design changes again. Microsoft describes a two-region pattern with cluster management across both clusters and a global traffic manager in front. Persistent volumes must be migrated at failover, and the database needs its own replication.
[[PH photo | id=P33p4 | family=photo | text="Exit plans are cheap early" | photo="Full-bleed real photo: emergency exit sign corridor; no identifiable faces, no logos" | kw="emergency exit sign corridor" | query="emergency exit sign corridor" | fallback="drawn illustration: exit sign" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
The cluster pattern does not protect your data for you. And test the regional failover end to end at least once a year, or assume it does not work.
[[T15 challenger | id=P34 | family=drawn | who=[CHALLENGER] | text="Doesn't the cloud's backup cover all that?" | motion="question card slides in from the left; words appear with the voice; music dips"]]
**[CHALLENGER]:** Doesn't the managed service's backup cover the database and everything else?
[[KT kinetic | id=P35 | family=drawn | text="Cluster backup ≠ database recovery." | motion="cluster backup icon covers the cluster only; the database icon stays outside with an amber ring" | sfx=tick | beats=0.8;4.2;7.5;10.9;14.3;17.7;21.0;24.4]]
**MARK:** No. A cluster backup protects the cluster. The database, MongoDB, and an in-cluster Kafka each need their own recovery method, with a tested time to recover. Agree the targets with the business first: how much data can be lost, and how long Maximo can be down. A four-hour recovery target and a twenty-four-hour one lead to very different designs and very different bills.

---

## 8. Questions to ask

[[CW chapter_wipe | id=P36 | family=drawn | text="Questions to ask" | hold=0.5 | sfx=whoosh | motion="0.6 s horizon-line wipe"]]
[[T13 checklist | id=P37 | family=slide | text="Put these in writing" | items="Which OpenShift releases are supported for our suite version and apps?; What may we customise in each option?; Who applies suite updates, and when?; How is the database recovered, and how fast?; What does exit look like?" | motion="question cards flip one by one into a 'sent' tray" | sfx=tick | beats=0.8;4.2;7.7;11.1;14.6;18.0;21.5;24.9;28.4;31.8;35.3;38.7;42.2;45.6]]
The decision record should fit on one page: the constraints and who confirmed them, the weights and who agreed them, the scores, the sensitivity result, and the chosen option. Before anything is signed, put five questions in writing to IBM and to the platform provider. Which OpenShift releases are supported for our suite version and applications? What may we customise in each option? Who applies suite updates, and on what notice? How is the database recovered, and how quickly? And what does leaving look like, if we ever need to? Keep the answers with the decision record, dated, because support statements change between releases and you will want to know what was true when you decided.

---

## 9. Close

### Part 4: Close
[[CW chapter_wipe | id=P38 | family=drawn | text="Close" | hold=0.5 | sfx=whoosh | motion="0.6 s horizon-line wipe"]]
[[PH photo | id=P39 | family=photo | text="Line. Constraints. Arithmetic." | photo="Full-bleed: surveyor's level on a tripod at sunrise, field background" | kw="surveyor level tripod sunrise; survey instrument field" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; three takeaways type in" | beats=0.8;4.8 | query="surveyor level tripod sunrise" | fallback="drawn illustration: Line. Constraints. Arithmetic. (engine plate, same caption)"]]
Three takeaways. Draw the responsibility line before you compare prices. Apply constraints before scores.
[[T03 pip | id=P40 | family=drawn | pip=Mark | main="recap list builds; metro line returns with the next station 'Database on Azure' pulsing; a red UNSUPPORTED stamp hovers over a database tile" | text="Next: choosing the Maximo database on Azure" | motion="Mark PiP lower right; recap builds; next station pulses" | beats=1.0;4.5;7.9;11.4;14.8;18.3;21.7;25.2]]
**MARK:** And show the arithmetic, including what happens when one weight moves. The guide on scaitechs.com has the scoring sheet, with the weights you can change, and the question list. Next: the database on Azure, where the most natural-looking managed database is the one Microsoft says is not supported.
[[EC end_card | id=P41 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Next: Choosing the Maximo Database on Azure" | pointers="Playlist: Moving to Maximo Application Suite 9.2; scoring sheet on scaitechs.com" | disclaimer="General information only, not professional advice. Examples and weights are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; next tile pulses" | beats=1.5;3.0]]
**MARK:** Thanks for watching. The organisations and weights were synthetic and I am AI-generated, so validate with the vendors' documentation and your own analysis.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  P04:
    milestones: ["Two decisions", "Four places", "The line", "Constraints", "Scoring", "Bad reasons", "Two regions", "Questions"]
  P16:
    columns: ["Self-managed", "Managed OpenShift", "As a Service"]
    rows:
      - ["Machines and network", "You", "Provider", "IBM"]
      - ["Cluster and its upgrades", "You", "Provider and Red Hat", "IBM"]
      - ["Operators and suite updates", "You", "You", "IBM"]
      - ["Database and backups", "You", "You", "IBM"]
      - ["Maximo configuration and data", "You", "You", "You"]
  P18:
    illustrative: true
    series:
      - {name: "Cluster", values: [60, 15, 0]}
      - {name: "Suite", values: [40, 40, 5]}
      - {name: "Database", values: [30, 30, 0]}
    groups: ["Self-managed", "Managed OpenShift", "As a Service"]
  P24:
    illustrative: true
    weights: {"Operating effort": 30, "Control and customisation": 25, "Integration fit": 20, "Cost over five years": 15, "Exit options": 10}
    scores:
      "Self-managed cloud": [2, 5, 4, 3, 4]
      "Managed OpenShift": [4, 4, 4, 3, 4]
      "As a Service": [5, 2, 2, 3, 2]
    totals: {"Self-managed cloud": 3.50, "Managed OpenShift": 3.85, "As a Service": 3.05}
  P25:
    illustrative: true
    weights_after: {"Operating effort": 15, "Control and customisation": 40, "Integration fit": 20, "Cost over five years": 15, "Exit options": 10}
    totals_after: {"Self-managed cloud": 3.95, "Managed OpenShift": 3.85, "As a Service": 2.60}
```
