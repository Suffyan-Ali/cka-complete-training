# Original timed practice

[Preparation guide](../exam-preparation/README.md) · [Lesson](../lessons/01-01.md) · [Lab setup](../practical-labs/01-01.md)

These are independently designed exercises. No confidential exam items are used.

## Checkpoint 01.01 · Eight minutes · 10 practice points

**Setup** · Complete the lab through its ready baseline and keep its shell open. Run this exercise before cleanup. Use ordinary kubectl for the timed section. No additional deletions are required.

**Scenario** · The duty engineer needs a concise handover. Management sees two green replicas. Determine what is actually under control and what the dashboard cannot demonstrate.

1. **One minute, 1 point.** Verify the context and generated namespace. Stop if they differ from the lab.
2. **Two minutes, 2 points.** Show desired and ready counts for `checkout` using a single query. Record the Deployment UID locally.
3. **Two minutes, 3 points.** Find the controlling owner of each Pod and of the ReplicaSet. Show that the parent UID matches the Deployment in step 2.
4. **Two minutes, 2 points.** List Pod UIDs, assigned nodes and container restart counts without dumping full YAML.
5. **One minute, 2 points.** A later sample has one new UID but unchanged parent UIDs. Explain what changed and identify one additional check for real customer availability.

Stop the clock before opening the reference. Award points for evidence, not command memorization. Scope mistakes invalidate the affected answers. Return to the lab for cleanup.

<details>
<summary>Reference queries and marking notes</summary>

```bash
kubectl config current-context
kubectl --context="$CKA_CTX" get namespace "$CKA_NS"
kubectl --context="$CKA_CTX" -n "$CKA_NS" get deploy checkout -o jsonpath='{.spec.replicas}{" "}{.status.readyReplicas}{" "}{.metadata.uid}{"\n"}'
kubectl --context="$CKA_CTX" -n "$CKA_NS" get rs,pods -l app=checkout -o custom-columns='CHILD:.metadata.name,UID:.metadata.uid,OWNER:.metadata.ownerReferences[0].name,PARENT_UID:.metadata.ownerReferences[0].uid,CONTROLS:.metadata.ownerReferences[0].controller'
kubectl --context="$CKA_CTX" -n "$CKA_NS" get pods -l app=checkout -o custom-columns='UID:.metadata.uid,NODE:.spec.nodeName,RESTARTS:.status.containerStatuses[0].restartCount'
```

For this single-owner template, verify the controlling flag is true. Both Pods point to one ReplicaSet UID. That set points to the Deployment UID. One new Pod UID establishes a replacement. It does not identify the initiating cause. In production, test a representative request through the actual client path. This lab has no public route.

</details>

## Full simulations planned for Module 14

Each planned mock lasts 120 minutes and uses a fresh cluster. The following blueprint describes the intended coverage. Full task sheets, reset instructions and scoring keys will be released at that stage.

| Practice allocation | Mock A · build and recover | Mock B · incident rotation |
|---|---|---|
| 25 points | kubeadm operations, scoped access and component packaging | HA, lifecycle, operators and extension interfaces |
| 15 points | Rollout, application configuration and probes | Admission, placement, scaling and recovery |
| 20 points | Service backends, DNS and Ingress | Isolation, Gateway routing and cross-node paths |
| 10 points | Static binding and reclaim choices | Dynamic class, consumer placement and mounts |
| 30 points | Node, control-plane, logs and resource incidents | Mixed runtime, application and network outages |

For course readiness, aim for at least 80/100 twice within the limit, with no unreviewed scope or safety errors. This is a personal training target. The official pass threshold is separate.
