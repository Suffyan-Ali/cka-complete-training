# Learning roadmap · 14 modules, 56 lessons

[Home](README.md) · [Objective IDs](syllabus.md) · [Lab requirements](modules/README.md) · [Progress](progress.md)

The sequence follows operational dependencies. Start with an existing lab if possible. Build a fresh cluster only on isolated guests in Module 02. Each module has four lessons and a practical exit test. The test is the outcome to demonstrate, not a direct exam prediction.

**Starting point** · [01.01 · Why a deleted Pod returns](lessons/01-01.md). [01.02 · From kubectl apply to a Ready Pod](lessons/01-02.md), [01.03 · How controllers catch up](lessons/01-03.md) and [01.04 · From scheduler to packet](lessons/01-04.md) are available. Module 2 begins with [02.01 · Host and network preparation](lessons/02-01.md). Later items are planned. Advance after the practical checkpoint or an explicit request to continue. An early advance leaves the practical marked pending.

## 01 · Architecture and reconciliation

Foundation · W4, T2, A7 · Placement and networking practice · W5, N1, N2, T5

- **01.01** [Desired state, ownership and Pod identity](lessons/01-01.md)
- **01.02** [API requests, discovery, kubeconfig, admission and readiness](lessons/01-02.md) · [Practical](practical-labs/01-02.md)
- **01.03** [etcd, Raft, LIST/WATCH, informers and reconciliation](lessons/01-03.md) · [Practical](practical-labs/01-03.md)
- **01.04** [Scheduler, kubelet, containerd, CRI, OCI, Linux namespaces, cgroups and Calico](lessons/01-04.md) · [Practical](practical-labs/01-04.md)

**Practical milestone** — Remove one owned Pod, compare UIDs, then localize a stalled reconciliation from evidence. Diagnose an unbound Pod and explain why a Ready server may reject remote traffic.

## 02 · Building a kubeadm cluster

Foundation · A2, A3, A7, T1

- **02.01** [Linux networking, routing, ports, time and address planning](lessons/02-01.md) · [Practical](practical-labs/02-01.md)
- **02.02** containerd, CRI socket, systemd cgroups, swap and version policy
- **02.03** kubeadm configuration, certificates, init and static Pods
- **02.04** Install a compatible Calico release, join and verify workers

**Practical milestone** — Build from clean VMs, diagnose one join or readiness failure and prove a Pod runs on a worker.

## 03 · Identity, permissions and admission

Administration · A1, W5

- **03.01** TLS, user identities, ServiceAccounts and authentication
- **03.02** Authorization, verbs, Roles, ClusterRoles and subresources
- **03.03** Bindings, scope, impersonation and permission tests
- **03.04** Admission, Pod Security, securityContext and namespace constraints

**Practical milestone** — Give a support identity log access, verify denied changes and repair a rejected workload without broadening its rights.

## 04 · Workload operations

Administration · W1, W2, W4, T4

- **04.01** Pods, labels, ReplicaSets, Deployments and selectors
- **04.02** Rolling updates, surge, availability, history and undo
- **04.03** ConfigMaps, Secrets, projected files and restart semantics
- **04.04** StatefulSets, DaemonSets, Jobs, CronJobs and failure policies

**Practical milestone** — Ship a faulty configuration, recover a known revision, verify the data source and select the right controller for three workload types.

## 05 · Scheduling and scaling

Administration · W3, W4, W5, T3

- **05.01** Requests, limits, quotas, LimitRange and Pending Pods
- **05.02** Filters and scores, affinity, taints, tolerations and topology spread
- **05.03** Readiness, startup and liveness probes, disruption and termination
- **05.04** Metrics API, HPA targets, load and stabilization

**Practical milestone** — Explain why aggregate free CPU cannot fit one Pod, fix placement and demonstrate scaling under bounded load.

## 06 · Pod and Service networking

Administration · N1, N3, A7, T5

- **06.01** Pod address model, CNI and Calico routing
- **06.02** Same-node and cross-node paths, namespaces, MTU and packet evidence
- **06.03** Selectors, EndpointSlices, ClusterIP, ports and kube-proxy
- **06.04** NodePort, LoadBalancer, traffic policies and an empty backend set

**Practical milestone** — Recover a Service with a selector or target port fault. Prove Pod, Service and external paths separately.

## 07 · DNS and isolation

Administration · N2, N6, T5

- **07.01** Resolver search paths, namespace names and headless discovery
- **07.02** CoreDNS service, Corefile, upstream forwarding and cache
- **07.03** Policy selectors, ingress, egress, additive allows and default denial
- **07.04** Dependency tests, DNS allowances and isolation failures

**Practical milestone** — Permit one client and deny another. Prove DNS and application traffic independently, including the reverse direction where relevant.

## 08 · Ingress and Gateway API

Administration · N4, N5, T5

- **08.01** IngressClass, controller selection and backend routing
- **08.02** Host and path match, TLS termination and test requests
- **08.03** GatewayClass, Gateway listeners, HTTPRoute and parent references
- **08.04** Attachment, allowed namespaces, conditions and backend references

**Practical milestone** — Serve a route through each implementation. Break attachment, read status, repair it and confirm the backend response.

## 09 · Persistent storage

Administration · S1, S2, S3, A7

- **09.01** Ephemeral storage, persistent data, block and filesystem modes
- **09.02** Static PV and PVC matching, access modes, retention and deletion
- **09.03** StorageClass, CSI provisioning, topology and binding time
- **09.04** Pending claims, attachment, mounts, permissions and recovery

**Practical milestone** — Bind one static and one dynamic claim. Write a marker, replace the consumer and verify retention before disposal.

## 10 · Cluster extensions and packaging

Advanced · A6, A8

- **10.01** Helm chart structure, values, rendering, install and rollback
- **10.02** Kustomize resources, overlays, patches and kubectl apply -k
- **10.03** API discovery, CRD schema, versions, scope and status
- **10.04** Install a compatible operator, configure a custom resource and check reconciliation

**Practical milestone** — Review rendered RBAC, install components both ways and distinguish a registered API from an active controller.

## 11 · Lifecycle and upgrades

Advanced · A4, T1

- **11.01** Inventory, deprecations, skew, backups and upgrade plan
- **11.02** Control-plane sequence, kubeadm upgrade and validation
- **11.03** Cordon, PDB, drain, kubelet upgrade, uncordon and smoke tests
- **11.04** Certificate expiry, rotation planning, abort criteria and incident notes

**Practical milestone** — Rehearse a one-minor upgrade in a clone, handle an eviction block and confirm capacity and availability afterward.

## 12 · Highly available control planes

Simulation · A5, T2

- **12.01** Stable API endpoint, load balancer, stacked and external etcd
- **12.02** Quorum, member health, leader election and single-node loss
- **12.03** Additional practice · snapshot integrity and recovery objectives
- **12.04** Additional practice · isolated etcd restore, revision handling and validation

**Practical milestone** — Keep the API reachable through one controlled failure. Separately restore a snapshot into isolation and verify objects and data boundaries.

## 13 · Incident response

Simulation · T1–T5

- **13.01** Node NotReady, leases, pressure, kubelet and runtime logs
- **13.02** API reachability, static Pod errors, scheduler and controller outages
- **13.03** Metrics, events, current and previous logs, OOMKilled and eviction
- **13.04** CrashLoopBackOff, ImagePullBackOff, Pending, DNS and Service failures

**Practical milestone** — Triage a mixed incident queue, identify the earliest failing layer, make the smallest repair and verify end-to-end recovery.

## 14 · Timed administration and review

Exam · All five domains

- **14.01** Terminal speed, navigation, host and context drills
- **14.02** Mock A · build, configure and recover
- **14.03** Mock B · mixed faults and maintenance
- **14.04** Retest weak domains, final revision and exam readiness

**Practical milestone** — Sit two original 120-minute simulations. Rebuild missed tasks without notes and log evidence for every fix.

## Pacing

Allow 45–90 minutes for a lesson and reserve a separate session for any recovery or multi-node lab. These are study estimates. After each module, retry the last task unaided and explain one failure from the previous module. During mixed review, allocate ten hours in proportion to the domains — 3 hours troubleshooting, 2½ architecture, 2 networking, 1½ workloads and 1 storage. Adjust after taking a mock.
