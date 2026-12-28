#!/usr/bin/env bash
# Source in a fresh Bash shell from the repository root. No writes on source.
# The learner runs apply, observe, test connectivity and cleanup explicitly.

node_lab_start() {
  local context record
  [[ -z "${NODELAB_NS:-}" ]] || { echo "Lab already active." >&2; return 1; }
  [[ -f yaml-examples/01-04.yaml ]] || { echo "Start at the repository root." >&2; return 1; }
  context=$(kubectl config current-context) || return 1
  [[ -n "$context" && "$context" == "${1:-}" ]] || {
    echo "The supplied lab context must match the reviewed current context." >&2
    return 1
  }
  record=$(kubectl --context="$context" create -f - \
    -o jsonpath='{.metadata.name}{" "}{.metadata.uid}' <<'NAMESPACE'
apiVersion: v1
kind: Namespace
metadata:
  generateName: cka-m01-l04-
  labels:
    training: cka-m01-l04
NAMESPACE
  ) || return 1
  NODELAB_CTX=$context
  read -r NODELAB_NS NODELAB_UID <<< "$record"
  printf 'Created %s on %s\n' "$NODELAB_NS" "$NODELAB_CTX"
  node_lab_check
}

node_lab_check() {
  local identity current
  [[ -n "${NODELAB_CTX:-}" && "${NODELAB_NS:-}" == cka-m01-l04-* && -n "${NODELAB_UID:-}" ]] || {
    echo "No valid Lesson 4 namespace in this shell." >&2
    return 1
  }
  current=$(kubectl config current-context) || return 1
  [[ "$current" == "$NODELAB_CTX" ]] || { echo "Context changed. Stop and inspect." >&2; return 1; }
  identity=$(kubectl --context="$NODELAB_CTX" get namespace "$NODELAB_NS" \
    -o jsonpath='{.metadata.uid}{" "}{.metadata.labels.training}') || return 1
  [[ "$identity" == "$NODELAB_UID cka-m01-l04" ]] || {
    echo "Namespace UID or label changed. Stop and inspect." >&2
    return 1
  }
}

k4() {
  node_lab_check || return 1
  kubectl --context="$NODELAB_CTX" --namespace="$NODELAB_NS" "$@"
}

node_lab_cleanup() {
  node_lab_check || return 1
  kubectl --context="$NODELAB_CTX" delete namespace "$NODELAB_NS" --wait=true --timeout=120s || return 1
  unset NODELAB_CTX NODELAB_NS NODELAB_UID
}

# Use only in the generated lab namespace. No writes to Nodes.
node_lab_blocked() {
  local exists
  node_lab_check || return 1
  exists=$(kubectl --context="$NODELAB_CTX" get nodes -l training.example.com/zone=absent -o name) || return 1
  [[ -z "$exists" ]] || { echo "The test label exists. Skip this drill." >&2; return 1; }
  local blocked
  blocked=$(kubectl patch --local --type=merge -f yaml-examples/01-04.yaml \
    -p '{"spec":{"nodeSelector":{"training.example.com/zone":"absent"}}}' -o yaml) || return 1
  k4 create -f - <<< "$blocked"
}

# A failed exec is an error. Only a completed in-Pod probe can report a blocked path.
node_lab_probe() {
  local ip
  ip=$(k4 get pod node-lab -o jsonpath='{.status.podIP}') || return 1
  [[ "$ip" == *.* ]] || { echo "This probe requires an IPv4 Pod address." >&2; return 1; }
  k4 exec client -c probe -- sh -c '
    command -v wget >/dev/null || exit 2
    if body=$(wget -q -T 3 -O - "http://$1:8080/"); then
      [ "$body" = node-lab-ok ] || exit 3
      echo reachable
    else
      echo unreachable
    fi
  ' sh "$ip"
}

node_lab_expect() {
  local result attempt
  for attempt in {1..12}; do
    result=$(node_lab_probe) || return 1
    if [[ "$result" == "$1" ]]; then
      printf "Attempt %s: %s\n" "$attempt" "$result"
      return 0
    fi
    sleep 2
  done
  echo "Expected $1, last probe returned $result." >&2
  return 1
}
