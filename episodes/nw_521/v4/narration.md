# OpenShift Configuration Choices That Matter for Maximo Application Suite 9.x: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; DB2 = "D B two"; OpenShift = "open shift"; NoExecute = "no execute"; NoSchedule = "no schedule"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1429. Estimated runtime at 150 wpm: 9:32 plus a 20 s end card.

## Part 1 (86 words, about 0.6 min)

### Hook

**NARRATION:** Four new machines start without an error. But the cluster can't use any of them, because of a number that somebody chose on the first day.

Some OpenShift settings take a minute to change. Others cost you a new cluster.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The teams and figures in the examples are invented.

Today we'll sort the choices for Maximo Application Suite nine by one question: how hard is it to change your mind?

## Part 2 (128 words, about 0.9 min)

### The cost of being wrong

**ADA:** Settle four things before anyone installs: the network of the machines, the other address ranges, the zones and the storage. A zone is a separate location inside one region.

Decide early who shares the cluster, and how much the suite is allowed to do in it.

The rest can start simple. You can change machine sizes, quotas and the number of pods later. A pod is a small running unit in the cluster.

**CHALLENGER:** Why not accept the defaults, and correct them when we know more?

**ADA:** For a quota, that's fine. You edit one object.

But Red Hat says that the machine range can't change after the installation. If that one is wrong, you build again. So give your longest meeting to the choice that you can't take back.

## Part 3 (270 words, about 1.8 min)

### Two mistakes with addresses

**ADA:** You choose three address ranges: one for machines, one for pods, and one for services. The last two are internal, so people often accept them without a check.

The first mistake is an overlap. Say the pod range also contains the address of your database server. A pod calls the database, looks inside the cluster, and finds nothing. So compare all three ranges with every network that Maximo must reach. And include the internal ranges of the OVN-Kubernetes network. Look them up in Red Hat's page for your version.

The second mistake is a range that's too small. OpenShift cuts the pod range into equal slices, and each node takes one. A node is one machine in the cluster. When the slices are gone, the cluster can't grow.

That's what happened to our invented team. They had three control machines and five workers. Six months later, they added four more workers. But somebody had chosen a small pod range, to save addresses. It held eight nodes, and all eight were in use.

**CHALLENGER:** Can't they just make the range bigger?

**ADA:** Sometimes. On a cluster that you manage yourself, with the OVN-Kubernetes network, Red Hat documents how to do it. But the addresses beside the old range must be free. In our example, they weren't. The team built a second cluster and moved the data.

And be careful on a live system. If the cluster uses a cluster-wide proxy, all nodes restart during this change. So plan a maintenance window. The size of the slices is even harder to change. Red Hat warns that the network is unstable during that work, and asks for a full test outside production first. On a managed service, ask the provider what it allows.

## Part 4 (213 words, about 1.4 min)

### Zones and disks are one decision

**ADA:** Many disks live in a single zone. A pod with such a disk can only start where the disk is. So choose zones and storage in the same meeting.

The suite needs two kinds of storage. A database wants a disk with one writer. Attachments want a shared place, where many pods can read and write. IBM's installer can't verify that the storage you pick really supports this. So test it with real files.

For production data, choose the setting that keeps the disk when somebody deletes the claim. A claim is the request that a pod uses to get its disk. But that setting only counts for new disks. An existing disk keeps its own rule. So on a live system, check the disk itself before anyone deletes a claim.

And keeping a disk isn't a backup. It won't protect you from a damaged disk or wrong data.

### The forgotten registry

**ADA:** One more thing needs a home. Manage builds its own image in the cluster, with your customisations inside. That image goes into the internal registry. On some platforms, OpenShift installs with the registry switched off. Check it before you activate Manage, and give it permanent storage. The worker machines need space as well. IBM strongly recommends at least three hundred gigabytes for each one.

## Part 5 (184 words, about 1.2 min)

### Can test and production share?

**CHALLENGER:** Two clusters cost more. Why can't test and production live together?

**ADA:** They can. But share a cluster only where you can share a bad day.

The strongest reason is the operator catalog. That's IBM's dated list of tested versions. IBM's update guide says that an update reaches every suite instance in the cluster. So you can't try next month's catalog in test alone.

Our starting point is two clusters: one for production, and one for everything else. A very small site may accept one. Then it loses the safe place to rehearse an update. Write that reason down.

### The catalog only goes forward

**ADA:** Choose a dated catalog, and record its name. You can move to a newer one, but IBM doesn't support going back.

Leave the approval of operator updates on automatic. An operator is a program that installs a product and keeps it in shape. IBM strongly discourages manual approval. But remember that Red Hat's operators follow their own catalogs, so watch those too.

And check OpenShift, the suite, MongoDB and the database as one set. Versions and support change, so check the official page before you decide.

## Part 6 (254 words, about 1.7 min)

### How much may the suite do?

**ADA:** Release nine point two has three permission modes. In the first, the suite manages its applications across the whole cluster. In the second, it does so only in projects that you prepare. In the third, it runs, but you manage the applications yourself.

State your choice, because IBM's installer and the operators don't start with the same default. And let the security team agree to it.

Can you change the mode later? One partner source says no. We couldn't confirm that, and it may be wrong. So ask IBM before you install.

### A mark that can stop a live system

**ADA:** Start with few groups of machines. Each group needs its own spare machine, so many small groups waste money.

You can mark a special group, so that ordinary pods stay away. That mark is called a taint. Put it on the exception, for example on machines with graphics cards, and not on the normal ones.

Now the warning. One kind of taint, called NoExecute, removes running pods at once, if they have no permission to stay. That can stop a live system in the middle of the day. The softer kind, NoSchedule, leaves running pods alone, but a replacement pod can't start there. So before you add any taint, check that other machines have room.

And a permission to stay doesn't send a pod to that machine. It only opens the door. You need a second rule to guide the pod there. Which of these rules Manage accepts for its own pods isn't confirmed, so check that before you design around it.

## Part 7 (142 words, about 0.9 min)

### The quota that waits until night

**ADA:** A quota limits what one project may use. On a shared cluster, it protects the neighbours. But it has a trap.

**CHALLENGER:** We set a quota last week, and nothing broke. So we're safe?

**ADA:** Not yet. A new quota doesn't stop the pods that already run. It can refuse them at their next restart, and that may be at night.

The refusal is quiet, too. There may be no failed pod to look at. You find the reason in the events of the project.

So on a live project, compare the quota with the real requests first. Then restart one pod in a quiet hour, and watch it come back. Leave room for updates as well, because an update can start new pods before it stops the old ones.

If production has its own cluster, we'd begin with alerts instead of tight quotas.

## Part 8 (152 words, about 1.0 min)

### Tomorrow morning

**ADA:** Tomorrow morning, write your three address ranges on one page. Beside them, write how many nodes the pod range can hold. We'd want room for twice the nodes that you plan today. Then ask the network team to sign the page.

If your cluster already runs, only read its settings, and change nothing yet. Treat the output as confidential, because it shows internal names and addresses.

AI can help you to draft the decision record, if you remove the secrets first. But it doesn't know your address plan, and it can invent a setting that looks right.

The article on the SCAITECHS website has the full list to sign before the installation.

### Close

**ADA:** Think longest about the choice that you can't take back.

**NARRATION:** Thanks for watching. The teams and figures were invented. Whether you can change the permission mode later is not confirmed, so ask IBM. And test every change outside production first.
