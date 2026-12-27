# Command notebook · 01.01

[Practical](../practical-labs/01-01.md) · [Failure guide](../troubleshooting/01-01.md)

Use the active lab shell after `lab_start`. The first block avoids the course shortcut so you can repeat the process anywhere. The variables are set by the lab. During a timed exercise use the actual task context and namespace.

## Orient before acting

```bash
kubectl config current-context
kubectl version
kubectl get nodes -o wide
kubectl --context="$CKA_CTX" -n "$CKA_NS" get deploy,rs,po -l app=checkout
kubectl explain deployment.spec.replicas
kubectl explain deployment.spec.template.spec.containers.readinessProbe
```

`--context` chooses the cluster and identity for one command. `-n` selects a namespace. Nodes are cluster-scoped. `-A` lists across namespaces when permitted. `-l` filters by label. `-o wide` adds columns such as the assigned node. `explain` queries the server's schema, useful when a field name or nesting level is unclear.

## Generate a draft without writing it to the cluster

```bash
kc create deployment draft --image=busybox:1.37.0 --replicas=2 --dry-run=client -o yaml
kc apply --dry-run=server -f yaml-examples/01-01.yaml
```

`create deployment` is an imperative instruction. Here client dry-run prints a starting document. The draft omits the lab's command, probes and security settings. Do not deploy it. A declarative manifest records the intended state. Edit and review the file, then use `apply -f`. The server preview also checks admission of that submitted object. The lab uses actual apply only after review. Avoid mixing quick changes and file-based management without updating the source of truth.

## Choose an output for the question

```bash
kc get deploy checkout -o jsonpath='{.spec.replicas}{"\t"}{.status.readyReplicas}{"\n"}'
kc get pods -l app=checkout -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.metadata.uid}{"\n"}{end}'
kc get pods -l app=checkout -o custom-columns='POD:.metadata.name,OWNER:.metadata.ownerReferences[0].kind,NODE:.spec.nodeName'
kc get rs -l app=checkout -o yaml
kc get events --sort-by=.metadata.creationTimestamp
```

JSONPath selects values. The result of a list lives under `.items`, whereas a named Deployment is a single object. `range` visits each entry. Literal tabs and newlines separate output. A missing status field can print blank before the controller reports. Custom columns make two observations easier to compare. Read YAML when you need full nested conditions or controlling owner references. Event creation time does not always reflect the last occurrence of a repeated event.

## Follow a change

```bash
kc rollout status deployment/checkout --timeout=180s
kc get pods -l app=checkout -w
```

Use Ctrl+C to end the watch. This stops the local observation. It leaves the workload running. A successful rollout before the fault does not prove later recovery. The lab compares UIDs and counts after the change.

## Ask the right component

```bash
kc describe rs -l app=checkout
pod=$(kc get pods -l app=checkout -o jsonpath='{.items[0].metadata.name}')
kc describe pod "$pod"
kc logs "$pod" -c web --tail=30 --timestamps
```

`describe` summarizes conditions and recent Events. `-c` specifies a container, `--tail` bounds log output. Use `--previous` only after a restart in the same Pod and only if previous logs are available. The first list item is convenient here because both lab replicas are equivalent. In an incident select the exact failing Pod. Do not assume list order indicates age.

**Timed habit** · Read the host instruction, check context, name the namespace on every command, narrow by resource or label, check the exact required field, then move on.
