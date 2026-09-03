#!/usr/bin/env bash
# orchestrator/dispatcher.sh — Divisão inteligente de tarefas complexas

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

TASK="${1:-}"
AGENTS="${2:-architect,backend,frontend,database,testing,debugging,security,docs}"
COMPLEXITY="${3:-}"

if [[ -z "$TASK" ]]; then
  echo "Usage: dispatcher.sh <task> [agents] [complexity]"
  echo "  task     — Descrição da tarefa"
  echo "  agents   — Lista de agentes (default: architect,backend,frontend,database,testing,debugging,security,docs)"
  echo "  complexity — LOW|MEDIUM|HIGH|VERY_HIGH (auto-detect if not provided)"
  exit 1
fi

echo "=========================================="
echo "  ANTIGRAVITY-CLI DISPATCHER"
echo "=========================================="
echo "Task: $TASK"
echo "Agents: $AGENTS"
echo ""

if [[ -z "$COMPLEXITY" ]]; then
  COMPLEXITY=$("$SCRIPT_DIR/../diagnostics/context-analyzer.sh" "$TASK")
fi

echo "Complexity: $COMPLEXITY"
echo ""

TASK_ID="task-$(date +%s)"
mkdir -p "/tmp/antigravity-cli/$TASK_ID"

cat > "/tmp/antigravity-cli/$TASK_ID/session.json" <<EOF
{
  "task_id": "$TASK_ID",
  "task": "$TASK",
  "complexity": "$COMPLEXITY",
  "agents": "$(echo "$AGENTS" | tr ',' ' ')",
  "phase": "dispatch",
  "started_at": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "artifacts": []
}
EOF

case "$COMPLEXITY" in
  LOW)
    echo "→ Tarefa simples, executando diretamente..."
    agy "$TASK"
    ;;
  MEDIUM)
    echo "→ Tarefa média, executando com monitoramento..."
    agy --monitor "$TASK"
    ;;
  HIGH)
    echo "→ Tarefa complexa, distribuindo para $(echo "$AGENTS" | tr ',' '\n' | wc -l) agentes..."
    "$SCRIPT_DIR/agent-spawner.sh" backend "$TASK" &
    "$SCRIPT_DIR/agent-spawner.sh" frontend "$TASK" &
    wait
    echo "→ Consolidação..."
    "$SCRIPT_DIR/consolidator.sh" "$TASK_ID"
    ;;
  VERY_HIGH)
    echo "→ Tarefa extremamente complexa, orquestração completa..."
    for AGENT in $(echo "$AGENTS" | tr ',' ' '); do
      "$SCRIPT_DIR/agent-spawner.sh" "$AGENT" "$TASK" &
    done
    wait
    echo "→ Consolidação final..."
    "$SCRIPT_DIR/consolidator.sh" "$TASK_ID"
    ;;
esac

echo ""
echo "=========================================="
echo "  DISPATCH COMPLETE"
echo "=========================================="
