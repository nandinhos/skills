#!/usr/bin/env bash
# orchestrator/consolidator.sh — Consolida resultados de múltiplos agentes

set -euo pipefail

TASK_ID="${1:-}"

if [[ -z "$TASK_ID" ]]; then
  echo "Usage: consolidator.sh <task-id>"
  exit 1
fi

WORKDIR="/tmp/antigravity-cli/$TASK_ID"
SKILL_DIR="$(dirname "$(dirname "$0")")"

if [[ ! -d "$WORKDIR" ]]; then
  echo "ERROR: Task directory not found: $WORKDIR"
  exit 1
fi

echo "=========================================="
echo "  CONSOLIDATOR — $TASK_ID"
echo "=========================================="
echo ""

ARTIFACTS=$(find "$WORKDIR" -name "*.md" -o -name "*.json" -o -name "*.sql" 2>/dev/null | head -20)

if [[ -z "$ARTIFACTS" ]]; then
  echo "No artifacts found to consolidate"
  exit 0
fi

echo "Artifacts found:"
echo "$ARTIFACTS"
echo ""

CONSOLIDATED="$WORKDIR/CONSOLIDATED.md"

cat > "$CONSOLIDATED" <<EOF
# Resultado Consolidado — $TASK_ID

## Visão Geral

Data: $(date -u +%Y-%m-%dT%H:%M:%SZ)

## Artefatos Gerados

$(echo "$ARTIFACTS" | while read f; do echo "- $f"; done)

## Análise de Duplicidades

Verificando duplicações...
EOF

echo "" >> "$CONSOLIDATED"

UNIQUE_SECTIONS=$(grep -h "^## " $ARTIFACTS 2>/dev/null | sort -u || true)

if [[ -n "$UNIQUE_SECTIONS" ]]; then
  echo "## Seções Únicas Identificadas" >> "$CONSOLIDATED"
  echo "$UNIQUE_SECTIONS" | while read s; do echo "- $s"; done >> "$CONSOLIDATED"
fi

cat >> "$CONSOLIDATED" <<EOF

## Síntese Final

$(cat "$WORKDIR/session.json" 2>/dev/null || echo "{}")

## Validação de Consistência

EOF

echo "Verificando consistência..." >> "$CONSOLIDATED"

if grep -rq "ERROR\|FAIL\|exception" $WORKDIR 2>/dev/null; then
  echo "⚠️ PROBLEMAS DETECTADOS — revisão manual necessária" >> "$CONSOLIDATED"
else
  echo "✓ Consolidação completa e consistente" >> "$CONSOLIDATED"
fi

echo ""
echo "✓ Consolidated output: $CONSOLIDATED"
echo ""

cat "$CONSOLIDATED"
