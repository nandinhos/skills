#!/usr/bin/env bash
# orchestrator/agent-spawner.sh — Cria subagentes dinâmicos via agy

set -euo pipefail

AGENT_TYPE="${1:-}"
SUBTASK="${2:-}"
CONTEXT="${3:-}"

if [[ -z "$AGENT_TYPE" ]] || [[ -z "$SUBTASK" ]]; then
  echo "Usage: agent-spawner.sh <type> <subtask> [context]"
  echo "  type    — architect | backend | frontend | database | testing | debugging | security | docs"
  echo "  subtask — Descrição da subtarefa"
  echo "  context — Contexto adicional (opcional)"
  exit 1
fi

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PROMPT_FILE="$SKILL_DIR/agents/${AGENT_TYPE}.md"

if [[ ! -f "$PROMPT_FILE" ]]; then
  echo "ERROR: Prompt file not found: $PROMPT_FILE"
  exit 1
fi

AGENT_ID="agent-${AGENT_TYPE}-$(date +%s)"
TASK_FILE="/tmp/antigravity-cli/${AGENT_ID}.task"

mkdir -p "/tmp/antigravity-cli"

cat > "$TASK_FILE" <<EOF
# Agente: $AGENT_TYPE
# ID: $AGENT_ID
# Subtarefa: $SUBTASK

## Contexto Fornecido
$CONTEXT

## Tarefa
$(cat "$PROMPT_FILE")
EOF

echo "→ Spawning agent: $AGENT_TYPE (ID: $AGENT_ID)"

case "$AGENT_TYPE" in
  architect)
    agy /goal "Analisar requisitos e propor arquitetura para: $SUBTASK. Considere: Clean Architecture, Hexagonal, DDD, SOLID. Output: $AGENT_ID.architect.md" --model=analytical
    ;;
  backend)
    agy /goal "Implementar backend para: $SUBTASK. Seguir práticas: DRY, KISS, YAGNI, Secure by Default. Output: $AGENT_ID.backend.md" --model=balanced
    ;;
  frontend)
    agy /goal "Implementar frontend para: $SUBTASK. Considerar: componentização, state management, responsividade. Output: $AGENT_ID.frontend.md" --model=balanced
    ;;
  database)
    agy /goal "Projetar schema e queries para: $SUBTASK. Normalizar, otimizar índices, documentar. Output: $AGENT_ID.database.md" --model=analytical
    ;;
  testing)
    agy /goal "Criar testes para: $SUBTASK. Cobertura mínima 80%, focar em casos críticos. Output: $AGENT_ID.testing.md" --model=deep
    ;;
  debugging)
    agy /goal "Diagnosticar e corrigir problema: $SUBTASK. Seguir pipeline: Detect, Reproduce, Analyze, Isolate, Fix, Validate, Document, Prevent. Output: $AGENT_ID.debugging.md" --model=reasoning
    ;;
  security)
    agy /goal "Auditar segurança de: $SUBTASK. Verificar: injection, XSS, CSRF, auth, encrypt. Output: $AGENT_ID.security.md" --model=analytical
    ;;
  docs)
    agy /goal "Documentar: $SUBTASK. Incluir: setup, usage, API, examples, troubleshooting. Output: $AGENT_ID.docs.md" --model=balanced
    ;;
  *)
    agy /goal "$SUBTASK" --model=balanced
    ;;
esac

echo "✓ Agent $AGENT_TYPE spawned and executing..."
