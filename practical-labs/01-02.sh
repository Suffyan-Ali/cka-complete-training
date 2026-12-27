#!/usr/bin/env bash
# Source in a fresh Bash shell from the repository root. No writes on source.
# The learner runs apply, observe, repair and cleanup explicitly.

api_lab_start() {
  local context record
  [[ -z "${TRACE_NS:-}" ]] || { echo "Lab already active." >&2; return 1; }
  [[ -f yaml-examples/deployment.yaml ]] || { echo "Start at the repository root." >&2; return 1; }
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
  generateName: cka-m01-l02-
  labels:
    training: cka-m01-l02
NAMESPACE
  ) || return 1
  TRACE_CTX=$context
  read -r TRACE_NS TRACE_UID <<< "$record"
  printf 'Created %s on %s\n' "$TRACE_NS" "$TRACE_CTX"
  api_lab_check
}

api_lab_check() {
  local identity current
  [[ -n "${TRACE_CTX:-}" && "${TRACE_NS:-}" == cka-m01-l02-* && -n "${TRACE_UID:-}" ]] || {
    echo "No valid Lesson 2 namespace in this shell." >&2
    return 1
  }
  current=$(kubectl config current-context) || return 1
  [[ "$current" == "$TRACE_CTX" ]] || { echo "Context changed. Stop and inspect." >&2; return 1; }
  identity=$(kubectl --context="$TRACE_CTX" get namespace "$TRACE_NS" \
    -o jsonpath='{.metadata.uid}{" "}{.metadata.labels.training}') || return 1
  [[ "$identity" == "$TRACE_UID cka-m01-l02" ]] || {
    echo "Namespace UID or label changed. Stop and inspect." >&2
    return 1
  }
}

k2() {
  api_lab_check || return 1
  kubectl --context="$TRACE_CTX" --namespace="$TRACE_NS" "$@"
}

api_lab_pod() {
  local name i
  for ((i=0; i<60; i++)); do
    name=$(k2 get pods -l app=api-trace -o jsonpath='{.items[*].metadata.name}') || return 1
    if [[ "$name" == api-trace-* && "$name" != *" "* ]]; then
      printf '%s\n' "$name"
      return 0
    fi
    sleep 1
  done
  echo "Expected exactly one api-trace Pod. Inspect the ReplicaSet and Events." >&2
  return 1
}

api_lab_cleanup() {
  api_lab_check || return 1
  kubectl --context="$TRACE_CTX" delete namespace "$TRACE_NS" --wait=true --timeout=120s || return 1
  unset TRACE_CTX TRACE_NS TRACE_UID
}
