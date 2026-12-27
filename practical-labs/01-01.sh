#!/usr/bin/env bash
# Source from the course root in a dedicated Bash terminal. Sourcing performs no writes.
lab_start() {
  local result
  if [[ -n "${CKA_NS:-}" ]]; then
    echo "A lab namespace is already set. Inspect it before starting again." >&2
    return 1
  fi
  [[ -f yaml-examples/01-01.yaml && -f practical-labs/evidence.py ]] || return 1
  command -v python3 >/dev/null || return 1
  CKA_CTX=$(kubectl config current-context) || return 1
  [[ -n "$CKA_CTX" && "$CKA_CTX" == "${1:-}" ]] || {
    echo "Pass the reviewed learning context as the only argument." >&2
    return 1
  }
  result=$(kubectl --context="$CKA_CTX" create -f - \
    -o jsonpath='{.metadata.name}{" "}{.metadata.uid}' <<'YAML'
apiVersion: v1
kind: Namespace
metadata:
  generateName: cka-m01-l01-
  labels:
    training: cka-m01-l01
YAML
  ) || return 1
  read -r CKA_NS CKA_NS_UID <<< "$result"
  printf 'Created %s on %s\n' "$CKA_NS" "$CKA_CTX"
  lab_guard
}

lab_guard() {
  local observed
  [[ -n "${CKA_CTX:-}" && "${CKA_NS:-}" == cka-m01-l01-* && -n "${CKA_NS_UID:-}" ]] || return 1
  [[ "$(kubectl config current-context)" == "$CKA_CTX" ]] || {
    echo "Context changed. Stop and inspect." >&2
    return 1
  }
  observed=$(kubectl --context="$CKA_CTX" get namespace "$CKA_NS" \
    -o jsonpath='{.metadata.uid}{" "}{.metadata.labels.training}') || return 1
  [[ "$observed" == "$CKA_NS_UID cka-m01-l01" ]] || {
    echo "Namespace identity mismatch. Stop and inspect." >&2
    return 1
  }
}

kc() {
  [[ -n "${CKA_CTX:-}" && "${CKA_NS:-}" == cka-m01-l01-* ]] || {
    echo "Start the lab first." >&2
    return 1
  }
  kubectl --context="$CKA_CTX" --namespace="$CKA_NS" "$@"
}

lab_snapshot() {
  local objects
  objects=$(kc get deployment,replicaset,pod -l app=checkout -o json) || return 1
  python3 practical-labs/evidence.py "$@" <<< "$objects"
}

lab_replace() {
  local before victim elapsed
  lab_guard || return 1
  before=$(lab_snapshot) || return 1
  victim=$(python3 -c 'import json,sys; print(sorted(json.load(sys.stdin)["pods"])[0])' <<< "$before") || return 1
  printf 'Before %s\n' "$before"
  kc delete pod "$victim" --wait=true --timeout=60s || return 1
  for ((elapsed=0; elapsed<60; elapsed++)); do
    if lab_snapshot "$before" 2>/dev/null; then
      return 0
    fi
    sleep 2
  done
  lab_snapshot "$before"
}

lab_cleanup() {
  lab_guard || return 1
  kubectl --context="$CKA_CTX" delete namespace "$CKA_NS" --wait=true --timeout=120s || return 1
  unset CKA_NS CKA_NS_UID CKA_CTX
}
