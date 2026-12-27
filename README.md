# Certified Kubernetes Administrator · Field course

**Suffyan Ali** · Kubernetes administration, troubleshooting and recovery  
**Exam track** v1.37 · **Reviewed** 27 December 2026 · [Official sources](references/README.md)

[![Lesson 1 cluster check](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-01.yml/badge.svg)](https://github.com/Suffyan-Ali/cka-complete-training/actions/workflows/lesson-01.yml)

A Pod disappears during a release. Two Pods are running again a few seconds later. Can you prove which controller replaced it, whether the original process merely restarted and whether customers can reach the replacement?

That is the first investigation in this course. Each investigation starts with a production question and ends with a check you can repeat on a disposable cluster.

**[Start Lesson 1](lessons/01-01.md)** · [Run the lab](practical-labs/01-01.md) · [Check progress](progress.md)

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

The full curriculum plan and **Module 01, Lesson 01** are available. Subsequent lessons are scheduled in the roadmap. Each release adds a lesson, an exercise with expected observations and cleanup, a diagnostic branch and a revision checkpoint. The public tracker records learning milestones separately from automated test results.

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

The reference lab uses an Ubuntu workstation and CentOS Stream 9 guests with kubeadm, containerd and Calico. The automated check uses a disposable kind cluster. It verifies one lab's behavior, not the host installation or a student's completion.

[More Kubernetes projects by Suffyan Ali](https://github.com/Suffyan-Ali/Suffyan-Ali/blob/main/KUBERNETES.md) are optional further practice. This is independent learning material. Practice scenarios are original and carry no endorsement by CNCF or the Linux Foundation.
