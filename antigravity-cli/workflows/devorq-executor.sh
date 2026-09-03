#!/usr/bin/env bash
# workflows/devorq-executor.sh — Pipeline DEVORQ completo

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

TASK="${1:-}"
PHASE="${2:-discover}"

if [[ -z "$TASK" ]]; then
  echo "Usage: devorq-executor.sh <task> [phase]"
  echo "  phase — discover | evaluate | validate | optimize | refine | qualify"
  exit 1
fi

WORKDIR="/tmp/devorq-$(date +%s)"
mkdir -p "$WORKDIR"

echo "=========================================="
echo "  DEVORQ EXECUTOR"
echo "=========================================="
echo "Task: $TASK"
echo "Starting Phase: $PHASE"
echo ""

execute_phase() {
  local PHASE=$1
  local TASK=$2
  local WORKDIR=$3

  echo "━━━ PHASE: $(echo $PHASE | tr '[:lower:]' '[:upper:]') ━━━"
  echo ""

  case $PHASE in
    discover)
      echo "1. DISCOVER — O que precisa ser feito?"
      echo "   Analisando requisitos e escopo..."
      agy --model=analytical "Discover for: $TASK. List: (1) core requirements, (2) dependencies, (3) constraints, (4) acceptance criteria. Output format: structured list." > "$WORKDIR/discover.md"
      cat "$WORKDIR/discover.md"
      echo ""
      ;;

    evaluate)
      echo "2. EVALUATE — Qual a melhor abordagem?"
      echo "   Avaliando opções e trade-offs..."
      agy --model=analytical "Evaluate approaches for: $TASK. Consider: (1) options, (2) pros/cons, (3) risks, (4) recommendation. Output format: comparison matrix." > "$WORKDIR/evaluate.md"
      cat "$WORKDIR/evaluate.md"
      echo ""
      ;;

    validate)
      echo "3. VALIDATE — A abordagem é válida?"
      echo "   Verificando viabilidade técnica..."
      agy --model=deep "Validate approach for: $TASK. Check: (1) feasibility, (2) security, (3) performance, (4) scalability. Output: pass/fail with reasoning." > "$WORKDIR/validate.md"
      cat "$WORKDIR/validate.md"
      echo ""
      ;;

    optimize)
      echo "4. OPTIMIZE — Como otimizar?"
      echo "   Identificando oportunidades de otimização..."
      agy --model=analytical "Optimize implementation of: $TASK. Consider: (1) performance, (2) maintainability, (3) costs, (4) complexity. Output: optimization suggestions ranked by impact." > "$WORKDIR/optimize.md"
      cat "$WORKDIR/optimize.md"
      echo ""
      ;;

    refine)
      echo "5. REFINE — Refinar implementação"
      echo "   Polindo código e documentação..."
      agy --model=balanced "Refine implementation of: $TASK. Focus on: (1) code quality, (2) error handling, (3) edge cases, (4) documentation. Output: improved implementation." > "$WORKDIR/refine.md"
      cat "$WORKDIR/refine.md"
      echo ""
      ;;

    qualify)
      echo "6. QUALIFY — A implementação está pronta?"
      echo "   Verificando critérios de aceite..."
      agy --model=deep "Qualify implementation of: $TASK. Verify: (1) all requirements met, (2) tests passing, (3) no regressions, (4) documentation complete. Output: readiness report with blockers if any." > "$WORKDIR/qualify.md"
      cat "$WORKDIR/qualify.md"
      echo ""
      ;;
  esac
}

PHASES="discover evaluate validate optimize refine qualify"
START_NEXT=false

for p in $PHASES; do
  if [[ "$p" == "$PHASE" ]] || [[ "$START_NEXT" == true ]]; then
    execute_phase "$p" "$TASK" "$WORKDIR"
    if [[ "$p" != "qualify" ]]; then
      echo ""
      read -p "Continue to next phase? [Y/n] " -n 1 -r
      echo ""
      if [[ $REPLY =~ ^[Nn]$ ]]; then
        echo "Pipeline paused. Resume with: devorq-executor.sh \"$TASK\" <next-phase>"
        break
      fi
    fi
    START_NEXT=true
  fi
done

echo "=========================================="
echo "  DEVORQ PIPELINE COMPLETE"
echo "=========================================="
echo "Results: $WORKDIR"
