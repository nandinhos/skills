#!/usr/bin/env bash
# workflows/autonomous-project.sh — Projeto autônomo completo

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

INTENT="${1:-}"
MAX_ITERATIONS="${2:-10}"

if [[ -z "$INTENT" ]]; then
  echo "Usage: autonomous-project.sh <intent> [max-iterations]"
  exit 1
fi

WORKDIR="/tmp/autonomous-$(date +%s)"
mkdir -p "$WORKDIR"

echo "=========================================="
echo "  AUTONOMOUS PROJECT MODE"
echo "=========================================="
echo "Intent: $INTENT"
echo "Max iterations: $MAX_ITERATIONS"
echo ""

ITERATION=0

while [[ $ITERATION -lt $MAX_ITERATIONS ]]; do
  ITERATION=$((ITERATION + 1))
  echo ""
  echo "━━━ ITERATION $ITERATION/$MAX_ITERATIONS ━━━"
  echo ""

  case $((ITERATION % 10)) in
    1)
      echo "[$ITERATION] ANÁLISE — Entendendo requisitos..."
      agy --model=analytical "Analyze project intent: $INTENT. Identify: (1) goals, (2) scope, (3) constraints, (4) stakeholders. Output: analysis document." > "$WORKDIR/analysis-$ITERATION.md"
      ;;
    2)
      echo "[$ITERATION] PLANEJAMENTO — Criando roadmap..."
      agy --model=analytical "Create execution plan for: $INTENT. Break into: (1) phases, (2) tasks, (3) dependencies, (4) timeline. Output: project plan." > "$WORKDIR/planning-$ITERATION.md"
      ;;
    3)
      echo "[$ITERATION] ARQUITETURA — Definindo estrutura..."
      agy --model=analytical "Design architecture for: $INTENT. Apply: Clean Architecture, SOLID, DDD where appropriate. Output: architecture document with diagrams." > "$WORKDIR/architecture-$ITERATION.md"
      ;;
    4)
      echo "[$ITERATION] IMPLEMENTAÇÃO — Codificando..."
      agy --model=balanced "Implement according to plan for: $INTENT. Follow: DRY, KISS, YAGNI, Secure by Default. Output: code with inline documentation." > "$WORKDIR/implementation-$ITERATION.md"
      ;;
    5)
      echo "[$ITERATION] TESTES — Criando validações..."
      agy --model=deep "Create tests for implementation of: $INTENT. Target: 80%+ coverage, critical paths. Output: test files." > "$WORKDIR/testing-$ITERATION.md"
      ;;
    6)
      echo "[$ITERATION] DEBUGGING — Verificando..."
      agy --model=reasoning "Debug implementation of: $INTENT. Find and fix: (1) errors, (2) edge cases, (3) performance issues. Output: fixed code." > "$WORKDIR/debugging-$ITERATION.md"
      ;;
    7)
      echo "[$ITERATION] REFATORAÇÃO — Otimizando..."
      agy --model=fast "Refactor implementation of: $INTENT. Improve: (1) code quality, (2) maintainability, (3) performance. Output: refactored code." > "$WORKDIR/refactoring-$ITERATION.md"
      ;;
    8)
      echo "[$ITERATION] DOCUMENTAÇÃO — Registrando..."
      agy --model=balanced "Document implementation of: $INTENT. Include: (1) setup, (2) usage, (3) API, (4) troubleshooting. Output: documentation." > "$WORKDIR/documentation-$ITERATION.md"
      ;;
    9)
      echo "[$ITERATION] VALIDAÇÃO — Verificando completeness..."
      agy --model=deep "Validate implementation of: $INTENT. Check: (1) all features, (2) tests pass, (3) no regressions, (4) documentation complete. Output: validation report." > "$WORKDIR/validation-$ITERATION.md"
      ;;
    0)
      echo "[$ITERATION] DEPLOY READINESS — Preparando para produção..."
      agy --model=analytical "Prepare for deploy: $INTENT. Check: (1) security, (2) performance, (3) monitoring, (4) rollback plan. Output: deploy readiness report." > "$WORKDIR/deploy-$ITERATION.md"
      ;;
  esac

  echo ""
  read -p "Continue autonomous execution? [Y/n/q] " -n 1 -r
  echo ""
  if [[ $REPLY =~ ^[Qq]$ ]]; then
    echo "Autonomous mode stopped by user"
    break
  fi

  "$SKILL_DIR/self-evolution/lesson-extractor.sh" "ITERATION $ITERATION: $INTENT" "$WORKDIR/output-$ITERATION.md"
done

echo "=========================================="
echo "  AUTONOMOUS COMPLETE"
echo "=========================================="
echo "Total iterations: $ITERATION"
echo "Session: $WORKDIR"
