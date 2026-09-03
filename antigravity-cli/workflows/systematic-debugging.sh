#!/usr/bin/env bash
# workflows/systematic-debugging.sh — Engine de debugging sistemático

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

ERROR_DESC="${1:-}"
CONTEXT="${2:-}"

if [[ -z "$ERROR_DESC" ]]; then
  echo "Usage: systematic-debugging.sh <error> [context]"
  echo "  error   — Descrição do erro"
  echo "  context — Contexto adicional (e.g., 'após refatoração do auth service')"
  exit 1
fi

WORKDIR="/tmp/debugging-$(date +%s)"
mkdir -p "$WORKDIR"

echo "=========================================="
echo "  SYSTEMATIC DEBUGGING ENGINE"
echo "=========================================="
echo "Error: $ERROR_DESC"
echo "Context: ${CONTEXT:-N/A}"
echo ""

run_phase() {
  local PHASE=$1
  local INPUT=$2
  local WORKDIR=$3

  echo "━━━ PHASE: $PHASE ━━━"

  case $PHASE in
    Detect)
      echo "→ Registrando erro..."
      echo "$INPUT" > "$WORKDIR/error.txt"
      echo "✓ Erro registrado: $ERROR_DESC"
      ;;

    Reproduce)
      echo "→ Reproduzindo erro..."
      agy --model=reasoning "Reproduce this error consistently: $INPUT. Find exact steps to trigger it. Output: numbered steps to reproduce." > "$WORKDIR/reproduce.txt"
      cat "$WORKDIR/reproduce.txt"
      ;;

    Analyze)
      echo "→ Analisando causa raiz..."
      agy --model=reasoning "Analyze error: $INPUT. Use: (1) stack trace, (2) logs, (3) code context. Find root cause. Output: root cause with evidence." > "$WORKDIR/analyze.txt"
      cat "$WORKDIR/analyze.txt"
      ;;

    Isolate)
      echo "→ Isolando componente problemático..."
      agy --model=reasoning "Isolate the exact component causing: $INPUT. Pinpoint file, function, line. Output: specific location of bug." > "$WORKDIR/isolate.txt"
      cat "$WORKDIR/isolate.txt"
      ;;

    Fix)
      echo "→ Aplicando correção..."
      agy --model=balanced "Fix this bug: $INPUT. Apply minimal change that solves problem. Output: diff or new code." > "$WORKDIR/fix.txt"
      cat "$WORKDIR/fix.txt"
      ;;

    Validate)
      echo "→ Validando correção..."
      agy --model=deep "Validate fix for: $INPUT. Run tests, check edge cases. Output: pass/fail with evidence." > "$WORKDIR/validate.txt"
      cat "$WORKDIR/validate.txt"
      ;;

    Document)
      echo "→ Documentando..."
      "$SKILL_DIR/self-evolution/lesson-extractor.sh" "FIX: $ERROR_DESC" "$CONTEXT"
      echo "✓ Documentado em knowledge/fix-history.md"
      ;;

    Prevent)
      echo "→ Implementando safeguards..."
      agy --model=balanced "Add safeguards to prevent regression of: $INPUT. Add: (1) test case, (2) assertion, (3) monitoring. Output: changes to prevent recurrence." > "$WORKDIR/prevent.txt"
      cat "$WORKDIR/prevent.txt"
      ;;
  esac

  echo ""
}

PHASES="Detect Reproduce Analyze Isolate Fix Validate Document Prevent"

for phase in $PHASES; do
  run_phase "$phase" "$ERROR_DESC" "$WORKDIR"

  if [[ "$phase" == "Fix" ]] || [[ "$phase" == "Validate" ]]; then
    echo ""
    read -p "Continue debugging pipeline? [Y/n] " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Nn]$ ]]; then
      echo "Pipeline paused at $phase"
      break
    fi
  fi
done

echo "=========================================="
echo "  DEBUGGING COMPLETE"
echo "=========================================="
echo "Session: $WORKDIR"
