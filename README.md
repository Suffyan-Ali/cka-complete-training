# Certified Kubernetes Administrator · Field course

**Suffyan Ali** · Kubernetes administration, troubleshooting and recovery  
**Exam track** v1.37 · **Reviewed** 27 December 2026 · [Official sources](references/README.md)

[![Lesson 1 cluster check](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-01.yml/badge.svg)](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-01.yml)

[![Lesson 2 cluster check](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-02.yml/badge.svg)](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-02.yml)

[![Lesson 3 consensus and reconciliation](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-03.yml/badge.svg)](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-03.yml)

[![Lesson 4 scheduling and Calico](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-04.yml/badge.svg)](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-04.yml)

[![Lesson 2.1 network preflight](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-02-01.yml/badge.svg)](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-02-01.yml)

A Pod disappears during a release. Two Pods are running again a few seconds later. Can you prove which controller replaced it, whether the original process merely restarted and whether customers can reach the replacement?

That is the first investigation in this course. Each investigation starts with a production question and ends with a check you can repeat on a disposable cluster.

## Module 1 · Architecture and reconciliation

| Lesson | Investigation | Practical |
|---|---|---|
| [01.01 · Why a deleted Pod returns](lessons/01-01.md) | Compare Pod UIDs and controlling owners | [Prove replacement](practical-labs/01-01.md) |
| [01.02 · From kubectl apply to a Ready Pod](lessons/01-02.md) | Follow the API write, scheduling and container execution | [Diagnose a 404 and restore readiness](practical-labs/01-02.md) |
| [01.03 · etcd, Raft and controller reconciliation](lessons/01-03.md) | Resume a watch after a scale and compare it with a client-go informer | [Scale one to three and test quorum](practical-labs/01-03.md) |
| [01.04 · From scheduler to Linux and Calico](lessons/01-04.md) | Trace a Pod through kubelet, CRI, containerd and OCI to a real process | [Prove isolation and restore remote access](practical-labs/01-04.md) |

[Track progress](progress.md) · [Two-container Pod](yaml-examples/01-04.yaml) · [Deployment](yaml-examples/01-03.yaml) · [Read-only Go observer](practical-labs/informer/main.go) · [Isolated Raft experiment](practical-labs/raft-demo.py)

## Module 2 · Building a kubeadm cluster

| Lesson | Investigation | Practical |
|---|---|---|
| [02.01 · Can these machines form a cluster?](lessons/02-01.md) | Trace Linux routes, check the API path and calculate address ranges before bootstrap | [Decide whether the hosts are ready](practical-labs/02-01.md) |

[Offline IPv4 planner](practical-labs/02-01-plan.py) · [Kubeadm example](yaml-examples/02-01.yaml) · [Practical evidence](progress.md)

## Course map

| Track | Start here | What you will find |
|---|---|---|
| Plan | [Roadmap](learning-roadmap.md) · [Module guide](modules/README.md) | 14 modules, 56 lessons, practical milestones and lab compatibility |
| Coverage | [Syllabus and changes](syllabus.md) | All 27 published competencies mapped to evidence |
| Understand | [Lesson notes](lessons/01-01.md) · [Architecture](architecture-diagrams/01-01.md) | Follow a Deployment from the API to a running container |
| Operate | [Lab](practical-labs/01-01.md) · [Manifest](yaml-examples/01-01.yaml) · [Command guide](kubectl-commands/README.md) | Inspect ownership, replace one Pod and verify recovery |
| Diagnose | [Troubleshooting](troubleshooting/01-01.md) | Choose the next command from the last boundary that worked |
| Rehearse | [Exam guide](exam-preparation/README.md) · [Timed exercise](mock-exams/README.md) | Practice constraints, scoring, review and two planned full simulations |

## Current release

**Module 02 is open.** [Lesson 2.1](lessons/02-01.md) was added on 28 December 2026. Start with the offline address cases or inspect an authorized lab. All four lessons in Module 01 remain available. The Lesson 1.4 [three-node cluster check](https://github.com/Suffyan-Ali/cka-complete-training/actions/runs/52226934173) uses Kubernetes 1.37, containerd and Calico 3.33.1. Subsequent lessons are scheduled in the roadmap. Each release adds a lesson, an exercise with expected observations and cleanup, a diagnostic branch and a revision checkpoint. The public tracker records learning milestones separately from automated test results.

```bash
git clone https://github.com/Suffyan-Ali/cka-complete-training.git
cd cka-complete-training
kubectl config current-context
kubectl version
kubectl get nodes
```

These are inspection commands. Confirm you are on a learning cluster before following the lab. Never paste kubeconfigs, tokens, certificates, raw logs or private endpoints into an issue. A missing cluster is a valid starting point. Use the evidence exercise in the lab and keep the live checkpoint open.

## How to use the material

1. Read the **why** and predict what will happen before running a command.
2. Trace the **what** through the objects and components in the diagram.
3. Practice the **how**, capture evidence, clean up and answer the checkpoint.
4. Repeat the timed task without the walkthrough. Record the first incorrect assumption and how you disproved it.

The reference lab uses an Ubuntu workstation and CentOS Stream 9 guests with kubeadm, containerd and Calico. The automated checks use disposable kind clusters and an independent three-process etcd experiment. They verify lab behavior. Host installation and learner completion are assessed separately.

[More Kubernetes projects by Suffyan Ali](https://github.com/Suffyan-Ali/Suffyan-Ali/blob/main/KUBERNETES.md) are optional further practice. This is independent learning material. Practice scenarios are original and carry no endorsement by CNCF or the Linux Foundation.
