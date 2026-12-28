#!/usr/bin/env bash
# Source in a fresh Bash shell from the repository root. No writes on source.
# The learner runs apply, observe, scale and cleanup explicitly.

loop_lab_start() {
  local context record
  [[ -z "${LOOP_NS:-}" ]] || { echo "Lab already active." >&2; return 1; }
  [[ -f yaml-examples/01-03.yaml ]] || { echo "Start at the repository root." >&2; return 1; }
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
  generateName: cka-m01-l03-
  labels:
    training: cka-m01-l03
NAMESPACE
  ) || return 1
  LOOP_CTX=$context
  read -r LOOP_NS LOOP_UID <<< "$record"
  printf 'Created %s on %s\n' "$LOOP_NS" "$LOOP_CTX"
  loop_lab_check
}

loop_lab_check() {
  local identity current
  [[ -n "${LOOP_CTX:-}" && "${LOOP_NS:-}" == cka-m01-l03-* && -n "${LOOP_UID:-}" ]] || {
    echo "No valid Lesson 3 namespace in this shell." >&2
    return 1
  }
  current=$(kubectl config current-context) || return 1
  [[ "$current" == "$LOOP_CTX" ]] || { echo "Context changed. Stop and inspect." >&2; return 1; }
  identity=$(kubectl --context="$LOOP_CTX" get namespace "$LOOP_NS" \
    -o jsonpath='{.metadata.uid}{" "}{.metadata.labels.training}') || return 1
  [[ "$identity" == "$LOOP_UID cka-m01-l03" ]] || {
    echo "Namespace UID or label changed. Stop and inspect." >&2
    return 1
  }
}

k3() {
  loop_lab_check || return 1
  kubectl --context="$LOOP_CTX" --namespace="$LOOP_NS" "$@"
}

loop_lab_cleanup() {
  loop_lab_check || return 1
  kubectl --context="$LOOP_CTX" delete namespace "$LOOP_NS" --wait=true --timeout=120s || return 1
  unset LOOP_CTX LOOP_NS LOOP_UID
}

# Use an explicit collection request so that LIST and WATCH have identical scope.
loop_list() {
  loop_lab_check || return 1
  kubectl --context="$LOOP_CTX" --request-timeout=20s get --raw \
    "/apis/apps/v1/namespaces/$LOOP_NS/deployments?fieldSelector=metadata.name%3Dcounter"
}

loop_watch() {
  local encoded collection
  loop_lab_check || return 1
  [[ -n "${1:-}" && "$1" != null ]] || { echo "Pass the LIST resourceVersion" >&2; return 1; }
  encoded=$(jq -nr --arg token "$1" '$token | @uri') || return 1
  collection="/apis/apps/v1/namespaces/$LOOP_NS/deployments?fieldSelector=metadata.name%3Dcounter"
  kubectl --context="$LOOP_CTX" --request-timeout=25s get --raw \
    "$collection&watch=true&resourceVersion=$encoded&timeoutSeconds=6"
}
