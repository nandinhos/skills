#!/usr/bin/env bash
# diagnostics/context-analyzer.sh — Analisa complexidade do contexto

set -euo pipefail

TASK="${1:-}"

if [[ -z "$TASK" ]]; then
  echo "Usage: context-analyzer.sh <task-description>"
  exit 1
fi

TASK_LOWER=$(echo "$TASK" | tr '[:upper:]' '[:lower:]')

COMPLEXITY="MEDIUM"

HIGH_COMPLEXITY_KEYWORDS=(
  "sistema" "sistema de" "arquitetura" "múltiplos" "complexo"
  "autenticação" "autorização" "pagamentos" "webhook" "api rest"
  "microserviços" "fila" "background" "scheduler" "cache"
  "docker" "kubernetes" "deploy" "ci/cd" "migration"
  "refatoração" "legado" "modernização" "migration"
)

VERY_HIGH_COMPLEXITY_KEYWORDS=(
  "novo projeto" "greenfield" "ddd" "domain driven"
  "event sourcing" "cqrs" " saga" "clean architecture"
  "hexagonal" "ports and adapters" "multi-tenant"
  "realtime" "websocket" "grpc" "graphQL"
)

for keyword in "${VERY_HIGH_COMPLEXITY_KEYWORDS[@]}"; do
  if [[ "$TASK_LOWER" == *"$keyword"* ]]; then
    COMPLEXITY="VERY_HIGH"
    break
  fi
done

if [[ "$COMPLEXITY" != "VERY_HIGH" ]]; then
  for keyword in "${HIGH_COMPLEXITY_KEYWORDS[@]}"; do
    if [[ "$TASK_LOWER" == *"$keyword"* ]]; then
      COMPLEXITY="HIGH"
      break
    fi
  done
fi

WORD_COUNT=$(echo "$TASK" | wc -w)
if [[ $WORD_COUNT -gt 50 ]]; then
  if [[ "$COMPLEXITY" == "LOW" ]]; then
    COMPLEXITY="MEDIUM"
  elif [[ "$COMPLEXITY" == "MEDIUM" ]]; then
    COMPLEXITY="HIGH"
  fi
fi

echo "$COMPLEXITY"
