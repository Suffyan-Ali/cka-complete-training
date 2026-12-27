# Reading room and version record

[Course](../README.md) · [Syllabus](../syllabus.md) · [Exam guide](../exam-preparation/README.md)

**Reviewed 27 December 2026 · Pakistan time.** Sources can change independently. Use the CNCF curriculum for scope, the Linux Foundation for rules and the release page for upstream versions.

## Curriculum and environment

| First-party source | What to verify |
|---|---|
| [CNCF curriculum index](https://github.com/cncf/curriculum) · [CKA text](https://github.com/cncf/curriculum/blob/main/cka/README.md) · [PDF](https://github.com/cncf/curriculum/blob/main/CKA_Curriculum.pdf) | v1.37 label, five domains and 27 competencies |
| [CNCF certification page](https://www.cncf.io/training/certification/cka/) · [Linux Foundation certification](https://training.linuxfoundation.org/certification/certified-kubernetes-administrator-cka/) | Domain weights and exam description |
| [CKA FAQ](https://docs.linuxfoundation.org/tc-docs/certification/faq-cka-ckad-cks) | v1.37 environment, duration, passing mark and approximate update timing |
| [Exam tips](https://docs.linuxfoundation.org/tc-docs/certification/tips-cka-and-ckad) · [Permitted resources](https://docs.linuxfoundation.org/tc-docs/certification/certification-resources-allowed) | Task range, equipment, terminal, host workflow and allowed documentation |
| [Kubernetes releases](https://kubernetes.io/releases/) · [Version skew](https://kubernetes.io/releases/version-skew-policy/) | Upstream v1.38.0 on the review date, compatible components and client versions |

## Archive comparison

[Curriculum snapshot](https://github.com/cncf/curriculum/tree/1e0dae46548505a7e7cb6f3b692bd04bf2c12381) · [v1.31](https://github.com/cncf/curriculum/blob/1e0dae46548505a7e7cb6f3b692bd04bf2c12381/old-versions/CKA_Curriculum_v1.31.pdf) · [v1.32](https://github.com/cncf/curriculum/blob/1e0dae46548505a7e7cb6f3b692bd04bf2c12381/old-versions/CKA_Curriculum_v1.32.pdf) · [v1.35](https://github.com/cncf/curriculum/blob/1e0dae46548505a7e7cb6f3b692bd04bf2c12381/old-versions/CKA_Curriculum_v1.35.pdf) · [Current PDF at review](https://github.com/cncf/curriculum/blob/1e0dae46548505a7e7cb6f3b692bd04bf2c12381/CKA_Curriculum.pdf)

The v1.32, v1.35 and reviewed current files produced the same SHA-256 digest, `634b793704485c2ac424a90902e0f8b28f7348a49814393434f808e3e78ec18c`. The v1.31 file differed. This comparison covers published outlines only. It makes no claim about exam tasks or their rotation.

## Lesson 01.01

- [Cluster components](https://kubernetes.io/docs/concepts/architecture/) and [controllers](https://kubernetes.io/docs/concepts/architecture/controller/) explain component roles and control loops.
- [API access](https://kubernetes.io/docs/concepts/security/controlling-access/) and [API concepts](https://kubernetes.io/docs/reference/using-api/api-concepts/) explain request processing, lists and watches.
- [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), [ReplicaSets](https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/) and [Pod lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/) cover ownership and identity.
- [Scheduling](https://kubernetes.io/docs/concepts/scheduling-eviction/kube-scheduler/), [CRI](https://kubernetes.io/docs/concepts/containers/cri/) and [network plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/) cover placement and execution.
- [kubectl JSONPath](https://kubernetes.io/docs/reference/kubectl/jsonpath/) and [disruptions](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/) explain queries and deletion risks.

## Lab tooling

[Kind release v0.33.0](https://github.com/kubernetes-sigs/kind/releases/tag/v0.33.0) supplies the pinned v1.37.0 node image for the [test workflow](../.github/workflows/lesson-01.yml). The workflow builds one control-plane node and one worker, runs the lab and tears down the test cluster. Check [run history](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-01.yml) for actual results. This runtime check does not cover CentOS installation, Calico-specific networking, HA or the exam environment.

Before a new course release, compare current scope, exam environment, allowed sources and upstream versions again. Record any material change in the syllabus and revalidate version-sensitive exercises.
