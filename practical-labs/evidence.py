"""Check a snapshot from kubectl. Only public lab object identities are printed."""

import json
import sys


def check(condition, reason):
    if not condition:
        raise SystemExit(reason)


def control(child, parent):
    refs = [r for r in child["metadata"].get("ownerReferences", []) if r.get("controller")]
    check(len(refs) == 1, "Expected one controlling owner.")
    ref = refs[0]
    check(
        ref["kind"] == parent["kind"]
        and ref["name"] == parent["metadata"]["name"]
        and ref["uid"] == parent["metadata"]["uid"],
        "Controlling owner changed.",
    )


def snapshot(objects):
    def group(kind):
        return [o for o in objects if o["kind"] == kind]

    deployments, sets, pods = group("Deployment"), group("ReplicaSet"), group("Pod")
    check(len(deployments) == len(sets) == 1, "Expected one Deployment and one ReplicaSet.")
    deploy, rs = deployments[0], sets[0]
    check(deploy["metadata"]["name"] == "checkout", "Unexpected Deployment.")
    control(rs, deploy)
    for obj in (deploy, rs):
        check(not obj["metadata"].get("deletionTimestamp"), "Owner is terminating.")
        check(obj["spec"].get("replicas") == 2, "Expected two desired replicas.")
        check(obj.get("status", {}).get("readyReplicas") == 2, "Waiting for two ready replicas.")
    check(len(pods) == 2, "Waiting for exactly two Pods.")
    identities = {}
    for pod in pods:
        control(pod, rs)
        meta = pod["metadata"]
        check(not meta.get("deletionTimestamp"), "Pod still terminating.")
        check(pod["spec"].get("nodeName"), "Pod has no node.")
        conditions = pod.get("status", {}).get("conditions", [])
        check(any(c["type"] == "Ready" and c["status"] == "True" for c in conditions),
              "Pod has not passed readiness.")
        identities[meta["name"]] = meta["uid"]
    check(len(set(identities.values())) == 2, "Need two different Pod UIDs.")
    return dict(deployment=deploy["metadata"]["uid"], rs=rs["metadata"]["uid"], pods=identities)


def compare(before, after):
    check(before["deployment"] == after["deployment"] and before["rs"] == after["rs"],
          "Parent identity changed. Check rollout history.")
    victim = sorted(before["pods"])[0]
    old, new = set(before["pods"].values()), set(after["pods"].values())
    check(old - new == {before["pods"][victim]} and len(new - old) == 1,
          "Expected exactly the deleted Pod UID to be replaced.")


if __name__ == "__main__":
    current = snapshot(json.load(sys.stdin)["items"])
    if len(sys.argv) == 2:
        compare(json.loads(sys.argv[1]), current)
        print("After", json.dumps(current, sort_keys=True))
        print("PASS: same Deployment and ReplicaSet, one new Pod UID, 2/2 Ready")
    else:
        print(json.dumps(current, sort_keys=True))
