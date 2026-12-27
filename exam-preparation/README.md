# CKA preparation · working under time pressure

[Home](../README.md) · [Scope](../syllabus.md) · [Timed practice](../mock-exams/README.md) · [Official rules](../references/README.md)

## Format checked on 27 December 2026

| Item | Current published information |
|---|---|
| CKA environment | Kubernetes v1.37 |
| Delivery | Remotely proctored, performance-based tasks in a Linux remote desktop |
| Workload | 15–20 tasks in 120 minutes |
| Passing score | 66% |
| Weighting | Troubleshooting 30%, architecture and installation 25%, networking 20%, workloads 15%, storage 10% |

The Linux Foundation describes an approximate four-to-eight-week transition after a new Kubernetes minor release. Do not assume a particular switchover date. Check the [FAQ](https://docs.linuxfoundation.org/tc-docs/certification/faq-cka-ckad-cks) and your candidate portal before each attempt.

## Equipment and permitted resources

Use a supported physical machine for the PSI Secure Browser. An Ubuntu lab, a guest VM and the testing machine have different roles. Check [current requirements](https://helpdesk.psionline.com/hc/en-gb/articles/4409608794260-PSI-Bridge-Platform-System-Requirements) and run the [PSI system check](https://syscheck.bridge.psiexams.com/) on the intended computer and connection. Use one active monitor, a movable webcam, microphone and reliable network. Check the required ID, room rules and closing of other applications in advance. Do not take the exam from inside a VM.

Use only resources allowed by the [current policy](https://docs.linuxfoundation.org/tc-docs/certification/certification-resources-allowed), accessed within the exam environment. Current sources include the Kubernetes documentation and blog, Helm documentation, CKA Gateway API documentation, task Quick Reference links, installed distribution documentation and permitted distribution packages. Kubernetes documentation search is allowed. Do not open outside search results. This repository, personal notes, public search engines and third-party assistance are not exam aids.

## Workstation drill

Read the task's host box. SSH from the base system to the specified host. When done, `exit` back to base before moving to another host. Nested SSH is unsupported. Never reboot the base. Use sudo on a designated host only when the task needs it. A correct answer on the wrong cluster will not solve the assigned problem.

The LF lists the `k` alias, Bash completion, `yq`, `curl`, `wget` and `man` on designated hosts. Use Ctrl+Shift+C and Ctrl+Shift+V in the Linux terminal. Practice these reads on a lab first.

```bash
hostname
kubectl config current-context
kubectl get namespaces
kubectl api-resources --namespaced=true
kubectl explain deployment.spec.strategy
kubectl get pods -A -o wide
```

Use `-n` explicitly. Use `--dry-run=client -o yaml` to generate a draft when supported, inspect it, apply to the intended namespace, then query the resulting object or test its behavior. Keep a short timeout on waits. For mutable task files, preserve a copy before editing where appropriate.

## Navigation targets

| Need | Navigate to or try |
|---|---|
| Field nesting | `kubectl explain` or the Kubernetes API reference |
| Deployment strategy or probe | Kubernetes docs search for Deployments or configuring probes |
| kubeadm maintenance | Search the matching Kubernetes version's upgrade guide and check the sequence |
| RBAC or NetworkPolicy | Start from the smallest official example and verify subject, namespace and selectors |
| Helm options | `helm help` or the allowed Helm command reference |
| Gateway attachment | Gateway API guides for HTTPRoute, then inspect parent conditions |

## Timing plan for practice

- **0–5 minutes** · Read the environment instructions and establish the host workflow.
- **5–80 minutes** · Complete high-confidence tasks. Verify each result before changing hosts.
- **80–108 minutes** · Return to uncertain tasks with a specific hypothesis. If stuck for several minutes with no new evidence, move on and return later.
- **108–120 minutes** · Recheck resource names, file paths, namespaces, rollout completion, routes and permission boundaries.

This is a study strategy. Domain percentages do not determine the number or order of individual tasks.

## Mistake log

| Task | Minutes | First wrong assumption | Evidence that disproved it | New habit | Retest |
|---|---|---|---|---|---|
| Example · Pod recovery | 9 | Running means Ready | Probe condition False | Inspect conditions before reporting | Repeat tomorrow |

Classify each miss as scope, syntax, conceptual gap, missing dependency, unsafe change or verification error. Redo the task without the solution one day later and again after a week.

## Final revision checklist

- [ ] Work from the designated host, recover from a wrong namespace and verify all file destinations.
- [ ] Build or maintain a kubeadm cluster and explain the HA and upgrade sequence.
- [ ] Apply RBAC with a positive and negative access test.
- [ ] Install and inspect components with Helm, Kustomize and an operator.
- [ ] Recover a rollout, fix placement, validate application configuration and check scaling.
- [ ] Trace direct Pod, Service, DNS, policy, Ingress and Gateway paths.
- [ ] Bind, mount and verify persistent storage and explain reclaim behavior.
- [ ] Diagnose a failed component, unavailable node, failed container and resource pressure.
- [ ] Complete both timed simulations, retest misses and verify official exam-day requirements.
