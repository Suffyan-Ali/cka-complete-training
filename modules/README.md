# Lab environments and boundaries

[Roadmap](../learning-roadmap.md) · [First practical](../practical-labs/01-01.md)

Run kubectl from whichever trusted machine already has access to your **lab**. The Ubuntu laptop can be that client. A CentOS Stream 9 VM may be a client, a control-plane node, a worker or an unconfigured guest. Check its actual role. A kubeadm cluster is a cluster assembled with kubeadm, not a distribution that guarantees a runtime, CNI or storage provider.

## Read-only inventory

```bash
kubectl config current-context
kubectl version
kubectl get nodes -o custom-columns='NODE:.metadata.name,VERSION:.status.nodeInfo.kubeletVersion,RUNTIME:.status.nodeInfo.containerRuntimeVersion'
kubectl get daemonsets -A
kubectl get storageclass
kubectl api-resources
```

On a guest you administer, `cat /etc/os-release` and `systemctl is-active kubelet containerd` check OS and services. Do not run host changes on your laptop by mistake. An RBAC denial means this identity cannot perform that inspection. It says nothing about whether a component exists.

| Module | Minimum for the full exercise |
|---|---|
| 01 · Architecture and reconciliation | One schedulable node. Runtime inspection later needs node access. |
| 02 · Building a kubeadm cluster | Dedicated cloned guests, console access, package and image mirrors. Never initialize an existing cluster. |
| 03 · Identity, permissions and admission | Isolated cluster with scoped admin and impersonation permission. No real credentials in Git. |
| 04 · Workload operations | Disposable namespace. Stateful persistence also needs a suitable volume. |
| 05 · Scheduling and scaling | Two workers for placement. Metrics provider for HPA. Optional GPU analogy requires no physical GPU. |
| 06 · Pod and Service networking | Two workers for cross-node traffic. LoadBalancer requires a provider or local implementation. |
| 07 · DNS and isolation | Policy-enforcing CNI, CoreDNS and approved diagnostic images. No shared DNS edits. |
| 08 · Ingress and Gateway API | Maintained compatible Ingress controller and Gateway API CRDs plus implementation. No cloud billing required. |
| 09 · Persistent storage | Disposable test volumes. Dynamic branch needs a CSI provisioner with matching capabilities. |
| 10 · Cluster extensions and packaging | Sandbox with permission for cluster-scoped resources, pinned compatible chart and operator. |
| 11 · Lifecycle and upgrades | Snapshot-capable multi-node clone, spare capacity, console and verified rollback plan. |
| 12 · Highly available control planes | Three control-plane guests and an endpoint for HA. Separate disconnected recovery lab. No production snapshot. |
| 13 · Incident response | Fault injection only on resettable guests. Metrics and cross-node exercises require their respective add-ons. |
| 14 · Timed administration and review | Independent resettable clusters, timer and practice environment with required controllers. No live exam content. |

## Compatibility decisions

- **One VM.** A Ready control-plane node can still have a NoSchedule taint. Use a worker or a disposable lab that allows scheduling. Preserve protective taints on shared clusters.
- **Calico.** Look for the actual installation namespace and configured dataplane. A DaemonSet alone does not prove cross-node connectivity or policy enforcement. A replacement Service implementation can make kube-proxy unnecessary.
- **Version.** Record the server and client minor versions. Use a supported kubectl within one minor of the API server and respect the tighter range in mixed-version control planes. Check API discovery and the add-on support matrix before choosing binaries. No upgrade is required just to start the course.
- **Storage and network.** Check the installed drivers, default class, supported access modes, route controllers and metrics APIs. No automatic assumption of dynamic disks, public addresses or GPUs.
- **Recovery.** Keep an independent console and snapshots for risky labs. Use expendable data. Snapshot access is privileged. Never commit kubeconfig, bootstrap tokens, keys, Secrets or etcd data.
- **No working cluster yet.** Complete the read-only case study in the first lab. Mark the practical as pending. You can request early progression to cluster setup and return to it later.

## Module 01 · Evidence for completion

Trace one reconciliation, distinguish a rejected request from a persisted object, identify who observes and writes each resource, then connect a scheduled Pod to its runtime. The first lesson assesses only reconciliation and identity. Later lessons deepen request processing, controllers and execution.
