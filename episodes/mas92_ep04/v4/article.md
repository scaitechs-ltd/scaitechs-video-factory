# OpenShift for Maximo Administrators: Your Old Job, Translated

*By Flavio Negri, SCAITECHS LTD*

At two in the morning an administrator fixes a property inside a running pod. At five past two the fix is gone, and nobody touched it. That reverted fix is OpenShift in one story: the platform keeps things the way they are declared, not the way they were last edited.

This guide is for people who ran Maximo 7.6.1 on WebSphere and now run Maximo Manage in Maximo Application Suite 9.2 on Red Hat OpenShift. It translates the old job task by task: vocabulary, commands, the request path, pod states, the weekly routine, and who does what. The upgrade itself, the platform choice, the database and sizing have their own guides in this series.

---

## 1. What does not change

Maximo Manage is still Maximo. Applications, data model, workflow, escalations, automation scripts, the integration framework, start centres and security groups work the way you know. What changed is the building the application lives in.

On WebSphere you had **named servers**: a UI cluster, a cron server, an integration server, perhaps a reporting server. In the suite the same split exists as **server bundles**: groups of identical pods with one role and a replica count.

| WebSphere setup | Manage bundle |
|---|---|
| Three-member UI cluster | `ui` bundle, 3 replicas |
| Cron server | `cron` bundle, usually 1 replica |
| Integration (MIF) server | `mea` bundle (queues and web services) |
| Report server | `report` bundle (BIRT work off the data-entry pods) |
| Single all-in-one server (small sites) | `all` bundle |

The scale is different: Microsoft notes that the suite with some standard applications deploys more than 800 pods. Nobody manages that by hand, which is why operators exist.

**Diagram for the illustrator:** on the left, three named JVM boxes (UI, CRON, MIF) on two servers. They dissolve into hexagons that regroup on the right into four labelled pod groups (ui ×3, cron ×1, mea ×2, report ×1), each with a small replica counter.

---

## 2. Ten concepts, not a career change

| Concept | One-line meaning for a Maximo administrator |
|---|---|
| Cluster | The set of machines OpenShift runs on |
| Namespace (project) | A named area of the cluster; the suite and Manage each use their own |
| Pod | One running instance of a container; the new JVM |
| Deployment | Keeps N identical pods running; the new cluster member list |
| Replica | One of those N pods |
| Service | A stable address in front of a set of pods |
| Route | The external URL the router maps to a service |
| Custom resource | A declaration of what a component should look like (e.g. ManageWorkspace) |
| Operator | Software that makes the running state match the custom resource |
| Persistent volume claim | A request for durable storage, with an access mode |

**Storage access modes** are the one concept to understand properly. Pods are disposable, so anything that must survive lives on a persistent volume, requested through a claim. *ReadWriteOnce* suits a database (one writer). *ReadWriteMany* suits attached documents, because every Manage pod must read the same files.

---

## 3. The translation table

| Old task (Maximo 7.6.1 on WebSphere) | New task (Maximo Application Suite 9.2 on OpenShift) |
|---|---|
| WebSphere cell and node agents | OpenShift cluster, namespace, kubelet |
| JVM | Pod |
| Cluster member | Replica |
| Restart a server | `oc rollout restart deployment/<bundle>` (pods replaced one at a time) |
| Add a JVM for month-end | Raise the bundle's replica count in the ManageWorkspace resource |
| Edit maximo.properties | Edit the workspace resource or the secret it references |
| JDBC data source in the admin console | Database settings in the workspace; password in a secret |
| Deploy a new EAR | Update the customisation archive; the operator builds and rolls out a new image |
| Read SystemOut.log | `oc logs`, or the central log store |
| Admin console | OpenShift web console and `oc` command line |
| Night-time "is it up" scripts | Readiness and liveness probes (plus your own user-journey probe) |

**Secrets and config maps.** Passwords and keys that sat in property files or WebSphere configuration now live in secrets; non-sensitive settings live in config maps. Pods read them at start-up. Neither is edited inside a running pod.

---

## 4. Operators win

An operator compares the custom resource (desired state) with what is running (actual state) and fixes the running side when they differ. A hand edit inside a pod is a difference, so the operator removes it. Hence the rule: **change the declaration, never the pod.**

Think of a thermostat: you set the temperature, not the boiler. Set the UI bundle to three replicas and the operator creates the third pod, waits for it to be ready, and keeps three running, even after a node failure.

For Manage, the declaration is the **ManageWorkspace** resource:

```yaml
apiVersion: apps.mas.ibm.com/v1
kind: ManageWorkspace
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
  podTemplates: []   # CPU and memory per bundle; takes precedence over passThroughDeployment since 9.0
```

*Illustrative: check field names against IBM's documentation for your release.*

**Keep these resources in version control** and apply them from there, with an approval step. A change typed once in a web console and never recorded is lost at the next upgrade.

---

## 5. Seven hops to a work order

When a planner opens a work order, the request passes:

1. **Browser**
2. **Corporate DNS and firewall**
3. **Cloud load balancer**
4. **OpenShift router** (matches the route; terminates or passes through TLS)
5. **Service** (stable address for the bundle)
6. **Manage UI pod** (Liberty, Java 25)
7. **Database**

When users say "Maximo is slow", measure each hop before blaming any. In a synthetic 1.8-second request trace, the browser took 0.1 s, network 0.2 s, router 0.05 s, pod 0.4 s and the database 1.05 s; tuning the pod would have changed little.

**Sessions.** A Maximo session lives in one UI pod, so the router keeps a user on the same pod. A rollout restart replaces pods one by one; users on a replaced pod log in again. Schedule rollout restarts for quiet hours, as you did with server restarts.

**Certificates.** Every certificate on the path (load balancer, router, workspace) has an expiry date and needs an owner. An expired certificate stops everything at once.

**Diagram for the illustrator:** a horizontal line of seven labelled stations; a glowing packet travels left to right; under each station a small latency chip.

---

## 6. Reading pod states like a log file

| State | Usually means | First command |
|---|---|---|
| Running, Ready | Container up and passing readiness | — |
| Pending | No node with enough requested CPU/memory, or storage cannot attach (zone, access mode) | `oc describe pod <pod>` (read Events) |
| CrashLoopBackOff | Starts, fails, retries | `oc logs <pod> --previous` |
| ImagePullBackOff | Cannot fetch the image | Check the pull secret and registry |
| OOMKilled | Hit its memory limit | Raise the limit in podTemplates |
| Completed | A job finished (normal for install and update jobs) | — |

Four commands cover most days:

```sh
oc get pods -n mas-<instance>-manage
oc describe pod <pod> -n mas-<instance>-manage
oc logs <pod> -n mas-<instance>-manage --previous
oc get events -n mas-<instance>-manage --sort-by=.lastTimestamp
```

**Command sheet: the old routine, translated.** Deployment and resource names differ by instance and workspace, so list them first and substitute.

```sh
NS=mas-<instance>-manage
oc get deployments -n $NS                                  # find the bundle deployment names
oc rollout restart deployment/<bundle-deployment> -n $NS   # the old "restart a server", one pod at a time
oc rollout status  deployment/<bundle-deployment> -n $NS   # wait until every replacement pod is ready
oc get manageworkspace -n $NS                              # the declaration you change instead of the pods
oc apply -f manageworkspace.yaml                           # replica or memory change, from version control
oc adm top pods -n $NS                                     # who is using CPU and memory right now
oc get pods -n $NS -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.status.containerStatuses[*].lastState.terminated.reason}{"\n"}{end}' | grep OOMKilled
```

Do not use `oc scale` on a Manage deployment: the operator sets the replica count back to the declared value, which is the opening story in a different form.

**Requests and limits.** A request is what the scheduler reserves on a node (a reserved parking bay); a limit is the most a pod may use. IBM's performance guidance suggests keeping limit overcommit on a node below 300%.

**Green is not healthy.** Every pod can be green while users cannot log in, because a certificate, an integration or the identity provider is broken. Add a synthetic probe that logs in and opens a work order every few minutes.

**Synthetic example.** After a node failure, a new UI pod stayed Pending for an hour. `describe` showed one line: its volume lived in one zone and the only free node was in another. The fix was a storage design that can follow the pod, decided up front.

---

## 7. Day-two routine

### Weekly

- [ ] Suite and operator status healthy
- [ ] Pod restarts and OOMKilled events reviewed (the new early warnings)
- [ ] Certificate expiry dates checked
- [ ] Backups ran; one restore tested this quarter
- [ ] Next catalog update planned

### Updates

On 7.6.1 a fix pack was a project every year or two. In the suite, IBM publishes catalog updates regularly. Staying current is a routine: test in a lower environment, read the release notes, promote.

### Capacity

Use the numbers. In a synthetic estate, OOMKilled events on the UI bundle rose to nine in month-end week. The fix was a realistic memory limit in the pod template, not more pods. Treat bundles differently: more UI replicas serve more users; more cron replicas do not make a cron task faster, and some tasks are designed to run in one place.

### Backups: five things

1. The database
2. MongoDB
3. Secrets, including the encryption keys
4. The custom resources that declare the suite
5. Persistent volumes (attached documents)

Prove a restore at least quarterly on a cluster you can break.

### Logs

A restarted pod takes its local log with it. Ship logs to a central store and agree retention with security and audit, because Maximo logs can contain personal data.

---

## 8. Who does what

| Activity | Platform team | Maximo administrator | DBA |
|---|---|---|---|
| Cluster upgrades and nodes | **Leads** | Informed | Informed |
| Operator catalog and suite updates | Consulted | **Leads** | Consulted |
| Workspace resources and bundles | Consulted | **Leads** | Informed |
| Database backups and standby | Informed | Informed | **Leads** |
| Maximo configuration and users | Informed | **Leads** | Informed |

Every row has exactly one lead. Agree the escalation path too: cluster issues go to the platform team and Red Hat; suite issues go to IBM. Both will ask for diagnostic bundles collected with their tools, so practise collecting them before an incident.

---

## 9. Building the skills

Three skills, one lab:
1. **Containers and images**: what a pod is, how images are pulled, why a pod is disposable.
2. **Operators and custom resources**: reading and changing a ManageWorkspace; watching the reconcile.
3. **Storage**: persistent volume claims, access modes, zones.

Give the team a non-production cluster they are allowed to break. Practise the four commands, a rollout restart, a replica change and a restore until they are boring.

---

## 10. A first month on the new platform (checklist)

**Week 1**
- [ ] Every administrator can list pods, describe one, read logs and events
- [ ] Rollout restart of a non-production bundle performed and timed
- [ ] Replica change applied from version control, with approval

**Week 2**
- [ ] Central log store receiving Manage logs; retention agreed
- [ ] User-journey probe live (login, open a work order)
- [ ] Certificate expiry dates in the team calendar

**Week 3**
- [ ] Backup of all five elements confirmed; restore tested on a non-production cluster
- [ ] Escalation paths to platform team, Red Hat and IBM rehearsed with a diagnostic bundle

**Week 4**
- [ ] First month-end observed: restarts, OOMKilled, response times per bundle
- [ ] Next catalog update planned in a lower environment

---

## 11. Common questions

**Can we still use the Maximo administrative applications?** Yes. System properties, cron tasks, logging configuration and the rest remain in Maximo. What moves to OpenShift is the server layer beneath.

**Where do we change a system property now?** Most properties remain in the System Properties application. Properties that were file-based on WebSphere move to the workspace configuration or its secret.

**Who restarts Maximo at night after a change?** Nobody by hand. Changes to declarations are rolled out by the operator; schedule them for quiet hours.

**Do we still need WebSphere skills?** Less of them. Liberty runs inside the pods and the operators configure it. Java and Maximo skills matter more than application-server skills.

---

## 12. Troubleshooting walk-through: "Maximo is slow this morning" (synthetic)

1. **User journey probe:** login takes 9 s instead of 2 s since 08:40. Real, not perception.
2. **Pods:** `oc get pods` shows all UI pods Running; one restarted twice overnight.
3. **Events:** `oc describe pod` on the restarted pod shows `OOMKilled` at 02:10 and 05:30.
4. **Logs:** `oc logs --previous` shows a large export running from a scheduled report at 02:00.
5. **Hop check:** database time per request has doubled since 08:30; router and pod times normal.
6. **Database:** a long-running report from the overnight schedule still holds locks.
7. **Fix today:** stop the runaway report; move the schedule to the report bundle and the read-only standby.
8. **Fix permanently:** raise the UI bundle memory limit in podTemplates (from version control, with approval); add an alert on OOMKilled.

The steps mirror the old routine (check the server, read SystemOut, look at the database), translated into the new commands.

---

## 13. Glossary for the service desk

| Term | Plain meaning |
|---|---|
| Pod restarted | One instance of Maximo was replaced; users on it may need to log in again |
| Rolling restart | Instances replaced one at a time; most users unaffected |
| Operator reconciling | The platform is applying a declared change; wait for it to finish |
| Pending pod | An instance cannot start yet (capacity or storage); the platform team investigates |
| Catalog update | The suite's software update channel; scheduled like a release |

---


## Template to copy: the desk card

Print sections 3 and 6 as a two-sided desk card for every administrator: the translation table on the front, pod states and the command sheet on the back, with your own namespace and deployment names filled in. Suggested file name: `openshift-desk-card-maximo.pdf`. Review it after every catalog update, because resource names and fields can change between releases.

---

## Sources

- Microsoft Learn, "Deploy IBM Maximo Application Suite on Azure" (pod counts, storage guidance): https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite
- IBM Maximo Application Suite performance guidance, "Sizing guidance" (overcommit, worker disk): https://ibm-mas.github.io/mas-performance/mas/sizing/guidance/
- IBM Docs, "Supported pods for Maximo Manage" (bundles, podTemplates precedence), ibm.com/docs
- Red Hat OpenShift documentation, "Understanding pods" and "Persistent storage": https://docs.openshift.com/
- Red Hat Cloud Experts, "Maximo Application Suite on ARO": https://cloud.redhat.com/experts/aro/mas/

---

*Disclaimer: this article gives general information only, not professional advice. All organisations and figures in the examples are synthetic. Commands and resource fragments are illustrative; check names and fields against IBM and Red Hat documentation for your release. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. IBM and Maximo are trademarks of IBM. Red Hat and OpenShift are trademarks of Red Hat, Inc.*
