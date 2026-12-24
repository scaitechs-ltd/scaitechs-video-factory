---
title: OpenShift for Maximo Administrators: Your Old Job, Translated
lead: You ran Maximo 7.6 on WebSphere, and now you must run it on Red Hat OpenShift. Most of your knowledge still counts. This article translates your daily tasks one by one, and gives you the commands, the pod states and the weekly routine for the new platform.
theme: maximo
photo: plant
---
## The Fix That Disappeared

At two in the morning, an administrator corrects a property inside a running pod. At five past two the correction is gone, and nobody touched it.

This is how OpenShift works. It keeps things as they are **declared**, not as someone last edited them. Learn this one idea and the rest is translation.

## The Application Stays, the Building Changes

Applications, data model, workflows, escalations, automation scripts, the integration framework, start centres and security groups work as before. The servers underneath are different.

On WebSphere you had named servers. In Maximo Application Suite 9.2 you have **server bundles**: groups of identical pods with one role. A **pod** is one running copy of the application, the new JVM.

:::fig change
{"title":"From Named Servers to Bundles","alt":"Five WebSphere roles and the Manage bundle that replaces each one. A user interface cluster with three members becomes the ui bundle with three replicas. The cron server becomes the cron bundle, usually one replica. The integration server becomes the mea bundle. The report server becomes the report bundle. One server for everything on a small site becomes the all bundle.","left":"WebSphere","right":"Manage bundle","rows":[["users","UI cluster, three members","users","ui, three replicas"],["clock","Cron server","clock","cron, usually one replica"],["plug","Integration server","plug","mea: queues and web services"],["file-text","Report server","file-text","report: BIRT away from users"],["server","One server for all","box","all: for small sites"]]}
:::

The scale is new as well. Microsoft notes that the suite with some standard applications deploys **more than 800 pods**. Nobody manages that by hand, so software called **operators** does it.

## Ten Words Cover Most Conversations

| Word | Meaning for a Maximo administrator |
|---|---|
| Cluster | The machines OpenShift runs on |
| Namespace (project) | A named area of the cluster; the suite and Manage each have their own |
| Pod | One running instance; the new JVM |
| Deployment | Keeps a number of identical pods running |
| Replica | One of those pods |
| Service | A stable address in front of a group of pods |
| Route | The external web address for a service |
| Custom resource | A declaration of how a component should look |
| Operator | Software that makes reality match the declaration |
| Persistent volume claim | A request for storage that survives a restart |

Learn storage properly. Pods are temporary, so anything that must survive needs a persistent volume. *ReadWriteOnce* suits a database, which has one writer. *ReadWriteMany* suits attached documents, because every Manage pod must read the same files.

## Your Old Tasks Have New Names

| On WebSphere | On OpenShift |
|---|---|
| Cell and node agents | Cluster, namespace, kubelet |
| JVM | Pod |
| Cluster member | Replica |
| Restart a server | `oc rollout restart deployment/<bundle>`: pods are replaced one at a time |
| Add a JVM for month-end | Raise the replica count in the ManageWorkspace resource |
| Edit `maximo.properties` | Edit the workspace resource, or the secret it uses |
| JDBC data source | Database settings in the workspace, password in a secret |
| Deploy a new EAR file | Update the customisation archive; the operator builds and rolls out a new image |
| Read `SystemOut.log` | `oc logs`, or the central log store |
| Admin console | OpenShift web console and the `oc` command line |
| “Is it up?” scripts at night | Readiness and liveness probes, plus your own user test |

Passwords and keys now live in **secrets**. Other settings live in **config maps**. Pods read both at start-up. Never edit them inside a running pod.

## Change the Declaration, Never the Pod

An operator compares the declaration with what is running. If they differ, it corrects the running side. Your edit inside a pod is not in the declaration. It is lost as soon as the pod is replaced.

:::fig chain
{"title":"How an Operator Keeps Its Promise","alt":"A chain of four boxes that repeats. You declare three user interface replicas in version control. The operator compares the declaration with what is running. It starts or replaces pods. Three pods are ready, even after a machine fails. A change in the declaration stays. A change inside a pod disappears.","items":[["file-code","You declare","three ui replicas"],["scan-search","Operator compares","declared and running"],["refresh-cw","Operator corrects","starts the missing pod"],["circle-check","Three pods run","even after a failure"]],"key":0,"loop":"It checks again and again, like a thermostat.","good":"**Change the declaration:** it stays.","bad":"**Edit inside the pod:** it disappears."}
:::

For Manage, the declaration is the **ManageWorkspace** resource. The example is illustrative: check the field names in IBM's documentation for your release.

```yaml
apiVersion: apps.mas.ibm.com/v1
kind: ManageWorkspace
metadata:
  name: <instance>-<workspace>
  namespace: mas-<instance>-manage
spec:
  settings:
    deployment:
      serverBundles:
        - name: ui
          bundleType: ui
          replica: 3
        - name: cron
          bundleType: cron
          replica: 1
        - name: mea
          bundleType: mea
          replica: 2
  # CPU and memory per bundle; since 9.0 it takes
  # precedence over passThroughDeployment
  podTemplates: []
```

:::warn
**Keep these files in version control**, and apply them from there with an approval step. Never store passwords or keys there, not even encoded: refer to a secret by name. If you type a change only in the web console, you can lose it when someone applies the file again or rebuilds the environment.
:::

## Measure Every Hop Before You Blame One

When a planner opens a work order, the request passes seven points: browser, company network and firewall, cloud load balancer, OpenShift router, service, Manage pod and database. The Manage pod runs Liberty with Java 25.

:::fig bars
{"title":"Where 1.8 Seconds Went","alt":"One slow request of 1.8 seconds, measured at each hop. Browser 0.1 seconds, network 0.2 seconds, router 0.05 seconds, Manage pod 0.4 seconds and database 1.05 seconds. The database takes the most time, so tuning the pod would change little.","items":[["Browser",0.1,"0.1 s"],["Network",0.2,"0.2 s"],["Router",0.05,"0.05 s"],["Manage pod",0.4,"0.4 s"],["Database",1.05,"1.05 s",true]],"why":"Tuning the pod would have changed little.","note":"Illustrative figures."}
:::

**Sessions.** A user session lives in one pod, and the router keeps the user there. In a rolling restart, users on a replaced pod must log in again. Plan restarts for quiet hours, as you did before.

**Certificates.** Every certificate on the path has an end date and needs an owner. One expired certificate stops everything at once.

## Read Pod States Like a Log File

| State | Usual meaning | First action |
|---|---|---|
| Running, Ready | Started and passing its checks | None |
| Pending | Too little free CPU or memory, or no storage | `oc describe pod <pod>`, read Events |
| CrashLoopBackOff | It starts, fails and tries again | `oc logs <pod> --previous` |
| ImagePullBackOff | It cannot fetch the image | Check the pull secret and the registry |
| OOMKilled (out of memory) | It reached its memory limit | Find what used the memory; if the load is normal, raise the limit in podTemplates |
| Completed | A job finished; normal for installs | None |

Four commands cover most days:

```sh
oc get pods -n mas-<instance>-manage
oc describe pod <pod> -n mas-<instance>-manage
oc logs <pod> -n mas-<instance>-manage --previous
oc get events -n mas-<instance>-manage --sort-by=.lastTimestamp
```

The next group replaces your old routine. Names differ in each installation, so list them first.

```sh
NS=mas-<instance>-manage
# Find the names of the bundle deployments
oc get deployments -n $NS
# The old "restart a server", one pod at a time; then wait until it is ready
oc rollout restart deployment/<bundle-deployment> -n $NS
oc rollout status deployment/<bundle-deployment> -n $NS
# See the declaration, compare it with your file, then apply the file from version control.
# The file must list every bundle: a bundle that is missing from the list can be removed
oc get manageworkspace -n $NS
oc diff -f manageworkspace.yaml
oc apply -f manageworkspace.yaml
# Who is using CPU and memory right now?
oc adm top pods -n $NS
# Which pods ran out of memory before their last restart?
oc get pods -n $NS -o \
  custom-columns='POD:.metadata.name,LAST:.status.containerStatuses[*].lastState.terminated.reason' \
  | grep OOMKilled
```

:::warn
**Do not use `oc scale` on a Manage deployment.** The operator sets the replica count back to the declared value.
:::

**Requests and limits.** A request is what OpenShift reserves for a pod, like a reserved parking bay. A limit is the most the pod may use. IBM's guidance suggests that the limits on a node stay below 300% of what it has.

**Green is not always healthy.** Every pod can be green while nobody can log in, because a certificate, an integration or the identity provider is broken. Add an automatic test that logs in and opens a work order every few minutes.

:::case
{"title":"Pending for an Hour","what":"After a machine failed, a new user interface pod stayed Pending for an hour.","why":"One line in the events explained it. The pod's storage was in one zone, and the only free machine was in another.","fix":"The team chose a storage design that can follow the pod. This is a decision to make at the start."}
:::

## Keep a Weekly Routine

:::checklist
{"title":"Every week","items":[["activity","Suite and operator status is healthy"],["triangle-alert","Pod restarts and OOMKilled events reviewed: these are the new early warnings"],["calendar-check","Certificate end dates checked"],["hard-drive","Backups ran, and one restore was tested this quarter"],["calendar","Next catalog update planned"]]}
:::

**Updates.** On Maximo 7.6, a fix pack was a project every year or two. Now IBM publishes catalog updates regularly. Test in a lower environment, read the release notes, then promote.

:::tip
**Control updates with a dated catalog, not with manual approval.** Leave operator approval on automatic: IBM strongly discourages manual approval. Promote the same dated catalog from test to production.
:::

**Capacity.** Use the numbers. In one invented estate, OOMKilled events rose to nine in month-end week. The answer was a realistic memory limit, not more pods. More ui replicas serve more users. More cron replicas do not make a cron task faster, and some tasks must run in one place.

**Logs.** A restarted pod takes its local log with it. Send logs to a central store. Agree how long to keep them with security and audit, because they can contain personal data.

:::fig hub
{"title":"Five Things to Back Up","alt":"A complete backup has five parts: the Manage database, MongoDB, the secrets including encryption keys, the custom resources that declare the suite, and the persistent volumes with attached documents.","center":["shield-check","A full backup"],"items":[["database","The database","the Maximo records"],["database","MongoDB","data of the suite itself"],["key","Secrets","including the encryption keys"],["file-code","Custom resources","the declarations of the suite"],["hard-drive","Persistent volumes","attached documents"]]}
:::

Prove a restore at least every quarter, on a cluster that you can break. Cut it off from live partners and live mail before Maximo starts, because the restored data still holds the production endpoints and active cron tasks.

## Give Every Task One Leader

| Activity | Platform team | Maximo administrator | DBA |
|---|---|---|---|
| Cluster upgrades and nodes | **Leads** | Informed | Informed |
| Catalog and suite updates | Consulted | **Leads** | Consulted |
| Workspace and bundles | Consulted | **Leads** | Informed |
| Database backups and standby | Informed | Informed | **Leads** |
| Maximo configuration and users | Informed | **Leads** | Informed |

Agree the support path too. Cluster problems go to the platform team and Red Hat. Suite problems go to IBM. Both ask for diagnostic files collected with their tools, so practise this before an incident.

## Practise in a Cluster You Can Break

Three skills matter: containers and images, operators and custom resources, and storage. Practise the four commands, a rolling restart, a replica change and a restore until they are boring.

:::fig quad
{"title":"Your First Month","alt":"A plan for four weeks. Week one: every administrator lists pods, reads logs and events, times a rolling restart and changes a replica count from version control. Week two: central logs, a user test and certificate dates. Week three: confirm all five backups, test a restore and rehearse the support path. Week four: observe the first month-end and plan the next update.","items":[["terminal","Week one","Read pods, logs and events; time a restart; change replicas","blue"],["bell","Week two","Central logs, a user test, certificate dates","teal"],["hard-drive","Week three","Test a restore; rehearse calls to Red Hat and IBM","purple"],["chart-line","Week four","Watch month-end; plan the next update","yellow"]]}
:::

## Follow One Slow Morning Step by Step

This invented case uses the old order: check the server, read the log, look at the database.

1. **User test:** login takes 9 seconds instead of 2 since 08:40. The problem is real.
2. **Pods:** `oc get pods` shows all ui pods running. One restarted twice in the night.
3. **Last state:** `oc describe pod` shows `OOMKilled` at 05:30, the latest stop only. The monitoring history shows another one at 02:10.
4. **Logs:** the central log store shows a large export from a scheduled report at 02:00. `oc logs --previous` cannot show it, because it reads only the last stopped run.
5. **Hops:** database time has doubled since 08:30. Router and pod times are normal.
6. **Database:** a long report from the night still holds locks.
7. **Fix today:** stop the report. Move its schedule to the report bundle and the read-only standby.
8. **Fix for good:** raise the ui memory limit in podTemplates, from version control and with approval. Add an alert on OOMKilled.

## Short Answers for Colleagues

- **Can we still use the administration applications?** Yes. System properties, cron tasks and logging stay in Maximo. Only the server layer moves.
- **Where do we change a system property?** Mostly in the System Properties application. Properties that were in files move to the workspace or its secret.
- **Who restarts Maximo at night after a change?** For a change in the workspace resource, nobody: the operator rolls it out. For a system property that needs a restart, you run a rolling restart. Do both in quiet hours.
- **Do we still need WebSphere skills?** Less. Liberty runs inside the pods, and operators configure it. Java and Maximo skills matter more.

The service desk needs only five phrases:

| Phrase | Plain meaning |
|---|---|
| Pod restarted | One copy of Maximo was replaced; its users may need to log in again |
| Rolling restart | Copies are replaced one at a time; most users notice nothing |
| Operator reconciling | The platform is applying a change; wait |
| Pending pod | A copy cannot start yet; the platform team investigates |
| Catalog update | The suite's update channel, planned like a release |

:::tip
**Make a desk card.** Print the task table on one side, and the pod states and commands on the other, with your own names filled in. Check it after every catalog update, because names and fields can change.
:::

Next, see [where your administration tasks live now](/guides-mas92-navigation) and [how to size the environments](/guides-mas92-sizing).

## Sources

- [Microsoft Learn, deploy IBM Maximo Application Suite on Azure](https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite)
- [IBM, sizing guidance for Maximo Application Suite](https://ibm-mas.github.io/mas-performance/mas/sizing/guidance/)
- IBM Docs, “Supported pods for Maximo Manage”, ibm.com/docs
- [Red Hat OpenShift documentation, pods and persistent storage](https://docs.openshift.com/)
- [Red Hat Cloud Experts, Maximo Application Suite on Azure Red Hat OpenShift](https://cloud.redhat.com/experts/aro/mas/)
