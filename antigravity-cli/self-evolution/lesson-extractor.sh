#!/usr/bin/env bash
# self-evolution/lesson-extractor.sh — Extrai aprendizados de cada execução

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
KNOWLEDGE_DIR="$SKILL_DIR/knowledge"

RESULT="${1:-}"
CONTEXT="${2:-}"

if [[ -z "$RESULT" ]]; then
  echo "Usage: lesson-extractor.sh <result> [context]"
  exit 1
fi

TIMESTAMP=$(date -u +%Y-%m-%dT%H:%M:%SZ)

echo "Extracting lessons from: $RESULT"

CATEGORY="unknown"

if echo "$RESULT" | grep -qi "FIX\|DEBUG\|ERROR"; then
  CATEGORY="fix"
elif echo "$RESULT" | grep -qi "ARCHITECT\|DESIGN"; then
  CATEGORY="architecture"
elif echo "$RESULT" | grep -qi "IMPLEMENT\|CODE"; then
  CATEGORY="implementation"
elif echo "$RESULT" | grep -qi "TEST\|QUALITY"; then
  CATEGORY="testing"
elif echo "$RESULT" | grep -qi "ITERATION\|LOOP"; then
  CATEGORY="process"
fi

LESSON_FILE="$KNOWLEDGE_DIR/lessons-learned.md"

if [[ ! -f "$LESSON_FILE" ]]; then
  cat > "$LESSON_FILE" <<EOF
# Lições Aprendidas

Registro de aprendizados extraídos de execuções da skill antigravity-cli.

---

## Formato

- **Data**: ISO timestamp
- **Categoria**: fix | architecture | implementation | testing | process
- **Contexto**: O que estava sendo feito
- **Aprendizado**: O que foi aprendido
- **Aplicação**: Como aplicar no futuro

---

EOF
fi

cat >> "$LESSON_FILE" <<EOF

## $TIMESTAMP [$CATEGORY]

**Contexto**: $CONTEXT

**Resultado**: $RESULT

**Lessons**:
$(agy --model=analytical "Extract key lessons from this result: $RESULT. Format: bullet points. Focus on: what went well, what didn't, what to do differently next time.")

EOF

echo "✓ Lesson extracted and saved to $LESSON_FILE"
