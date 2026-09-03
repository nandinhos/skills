#!/usr/bin/env bash
# workflows/continuous-refactor.sh — Refatoração contínua self-improve

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

TARGET="${1:-all}"
SCOPE="${2:-standard}"

if [[ -z "$TARGET" ]]; then
  echo "Usage: continuous-refactor.sh [target] [scope]"
  echo "  target — arquivo, diretório, ou 'all'"
  echo "  scope  — quick | standard | deep"
  exit 1
fi

WORKDIR="/tmp/refactor-$(date +%s)"
mkdir -p "$WORKDIR"

echo "=========================================="
echo "  CONTINUOUS REFACTORING"
echo "=========================================="
echo "Target: $TARGET"
echo "Scope: $SCOPE"
echo ""

case "$SCOPE" in
  quick)
    echo "Mode: QUICK — Identificando issues críticos..."
    agy --model=fast "Quick refactor analysis of: $TARGET. Find only: (1) critical bugs, (2) major code smells. Output: prioritized list." > "$WORKDIR/quick-report.md"
    cat "$WORKDIR/quick-report.md"
    ;;
  standard)
    echo "Mode: STANDARD — Análise completa..."
    agy --model=balanced "Standard refactor analysis of: $TARGET. Check: (1) SOLID violations, (2) DRY violations, (3) duplicated code, (4) performance issues. Output: detailed report." > "$WORKDIR/standard-report.md"
    cat "$WORKDIR/standard-report.md"
    ;;
  deep)
    echo "Mode: DEEP — Análise profunda..."
    echo "Phase 1: Code smells..."
    agy --model=analytical "Deep code smell analysis of: $TARGET. Find: (1) all SOLID violations, (2) all DRY violations, (3) KISS violations, (4) YAGNI violations. Output: comprehensive list." > "$WORKDIR/deep-smells.md"
    echo "Phase 2: Architecture issues..."
    agy --model=analytical "Deep architecture analysis of: $TARGET. Check: (1) layering, (2) dependencies, (3) coupling, (4) cohesion. Output: architecture report." > "$WORKDIR/deep-arch.md"
    echo "Phase 3: Optimization opportunities..."
    agy --model=analytical "Deep optimization analysis of: $TARGET. Find: (1) performance issues, (2) memory leaks, (3) scalability concerns. Output: optimization report." > "$WORKDIR/deep-optimize.md"
    echo "Phase 4: Security issues..."
    agy --model=analytical "Security analysis of: $TARGET. Check: (1) injection, (2) XSS, (3) auth issues, (4) data exposure. Output: security report." > "$WORKDIR/deep-security.md"
    cat "$WORKDIR/deep-smells.md"
    cat "$WORKDIR/deep-arch.md"
    cat "$WORKDIR/deep-optimize.md"
    cat "$WORKDIR/deep-security.md"
    ;;
esac

echo ""
echo "Refactoring suggestions:" > "$WORKDIR/refactor-actions.md"
agy --model=balanced "Generate specific refactoring actions for issues found in: $TARGET. Format: actionable steps with priority. Output: numbered list of changes." >> "$WORKDIR/refactor-actions.md"

echo ""
echo "=========================================="
echo "  REFACTORING ANALYSIS COMPLETE"
echo "=========================================="
echo "Reports: $WORKDIR"
echo ""

read -p "Apply suggested refactoring? [y/N] " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
  echo "Applying refactoring..."
  agy --model=fast "Apply the suggested refactoring to: $TARGET. Make minimal changes. Output: applied changes diff." > "$WORKDIR/applied-refactor.md"
  echo "✓ Refactoring applied"
else
  echo "Skipped — manual review required"
fi
