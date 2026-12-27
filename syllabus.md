# CKA syllabus and coverage

[Course](README.md) · [Detailed roadmap](learning-roadmap.md) · [Primary sources and archive](references/README.md)

**Research snapshot · 27 December 2026**  
The CNCF curriculum index labels the CKA **v1.37**. The Linux Foundation lists Kubernetes **v1.37** in the exam. Upstream Kubernetes **v1.38.0** shipped on 16 December 2026. Treat these as three separate checks. The exam patch version is unspecified. Recheck the FAQ before booking and again before the last mock.

Each row below paraphrases one official competency. The IDs, lesson numbers and pass evidence are course design choices. Each row specifies what to practice, without predicting particular tasks or scoring individual competencies.

## Cluster Architecture, Installation & Configuration · 25%

| ID | Official scope in plain English | Lesson anchors | Demonstrate |
|---|---|---|---|
| A1 | Administer role-based access | 03.02–03.03 | Bind a scoped reader and demonstrate both an allowed read and a denied change |
| A2 | Prepare machines and network for installation | 02.01–02.02 | Detect a runtime, routing or prerequisites mismatch before initialization |
| A3 | Build and operate a cluster with kubeadm | 02.03–02.04 | Initialize, join a worker and verify both system Pods and workload placement |
| A4 | Maintain a cluster across its lifecycle | 11.01–11.03 | Plan a supported version transition, drain, upgrade, check and restore scheduling |
| A5 | Deliver a highly available control plane | 12.01–12.02 | Reach the shared API endpoint during loss of one replica |
| A6 | Install components with Helm and Kustomize | 10.01–10.02 | Render, inspect, install and verify a chart and a customized base |
| A7 | Understand runtime, network and storage extension points | 01.04, 02.02, 06.01, 09.03 | Classify a failed sandbox, network setup or volume mount by interface |
| A8 | Work with custom resource definitions and operators | 10.03–10.04 | Install a controller, submit its resource and verify reconciliation |

## Workloads & Scheduling · 15%

| ID | Official scope in plain English | Lesson anchors | Demonstrate |
|---|---|---|---|
| W1 | Manage Deployment revisions, updates and reversions | 04.01–04.02 | Recover a failed update and verify the running revision |
| W2 | Supply application configuration and sensitive data | 04.03 | Test environment and file consumption without printing secret values |
| W3 | Set up automatic workload scaling | 05.04 | Show a valid metric and explain a replica decision |
| W4 | Build resilient applications with controller primitives | 01.01, 04.01, 04.04, 05.03 | Distinguish a restarted container from a replacement Pod and verify readiness |
| W5 | Control Pod admission, placement and resources | 03.04, 05.01–05.02 | Diagnose admission denial separately from scheduling failure and fix both |

## Services & Networking · 20%

| ID | Official scope in plain English | Lesson anchors | Demonstrate |
|---|---|---|---|
| N1 | Explain and check the path between Pods | 06.01–06.02 | Test direct Pod traffic on one node and across nodes |
| N2 | Write policies and verify real traffic enforcement | 07.03–07.04 | Prove one allowed and one denied connection, then verify DNS |
| N3 | Use internal, node and load-balanced Services with backends | 06.03–06.04 | Trace the selector, ready EndpointSlices, ports and external implementation |
| N4 | Route incoming requests with Gateway API | 08.03–08.04 | Attach an HTTPRoute, inspect conditions and verify host and path |
| N5 | Configure Ingress and its controller | 08.01–08.02 | Identify the class and demonstrate host/path routing |
| N6 | Operate cluster DNS with CoreDNS | 07.01–07.02 | Resolve short and fully qualified names and isolate a DNS failure |

## Storage · 10%

| ID | Official scope in plain English | Lesson anchors | Demonstrate |
|---|---|---|---|
| S1 | Configure classes and on-demand provisioning | 09.03–09.04 | Bind a provisioned claim and explain delayed binding |
| S2 | Choose volume types, access modes and reclaim behavior | 09.01–09.02 | Predict access, filesystem or block behavior and data disposition |
| S3 | Administer persistent volumes and claims | 09.02–09.04 | Repair a binding mismatch and prove data survives Pod recreation |

## Troubleshooting · 30%

| ID | Official scope in plain English | Lesson anchors | Demonstrate |
|---|---|---|---|
| T1 | Diagnose node and cluster faults | 02.04, 11.03, 13.01 | Distinguish a missing heartbeat from a reported kubelet fault |
| T2 | Isolate faults in Kubernetes components | 01.03, 12.02, 13.02 | Locate the stalled operation using API, host and runtime evidence |
| T3 | Measure resource consumption across nodes and applications | 05.04, 13.03 | Compare observed usage to requests and limits, account for absent metrics |
| T4 | Collect and interpret container output | 04.04, 13.03–13.04 | Select the right container, retrieve previous logs and correlate termination |
| T5 | Investigate broken Services and network paths | 06.04, 07.04, 08.04, 13.04 | Separate DNS, backend, policy, Service and routing faults |

**Coverage check** · 8 + 5 + 6 + 3 + 5 = 27 competencies. The weights total 100%. Troubleshooting runs through the course, including short failure drills in earlier modules.

## What changed

Comparing the [v1.31 archive](https://github.com/cncf/curriculum/blob/main/old-versions/CKA_Curriculum_v1.31.pdf) with [the current outline](https://github.com/cncf/curriculum/blob/main/CKA_Curriculum.pdf) shows that the five percentages stayed the same. The archived v1.32 and v1.35 PDFs and the current PDF were byte-identical in this review. A newer exam environment does not imply new objective wording.

| Older emphasis | Present emphasis | Course decision |
|---|---|---|
| Individual kubeadm upgrade and etcd restore items | Cluster lifecycle and HA | Practice upgrades under A4. Keep etcd snapshot and recovery as additional operational training |
| Generic templating and scaling | Helm and Kustomize for components, autoscaling, Pod admission and scheduling | Test rendered objects and actual placement or metric behavior |
| Host networking and choosing a CNI | Extension interfaces, enforced policies, Gateway API alongside Ingress | Study all three interfaces and test both entry paths |
| Basic storage and application attachment | Provisioning, volume choices, PV and PVC management | Exercise both manual and dynamic binding |
| Node logs and application failures | Cluster and node diagnosis, resource use, output streams and network faults | Combine events, logs, resource evidence and connectivity tests |

CRDs and operator setup are explicit today. Authentication internals, CRI implementation details, Calico internals, hardening, disaster recovery drills and change-management practices support administration. They are not additional weighted domains. An unlisted example can still support a broader competency.
