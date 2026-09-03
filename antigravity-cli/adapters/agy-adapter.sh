#!/usr/bin/env bash
# adapters/agy-adapter.sh — Adapter principal para AGY

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

COMMAND="${1:-}"
shift || true

case "$COMMAND" in
  invoke)
    TASK="$*"
    echo "→ Invoking AGY: $TASK"
    agy "$TASK"
    ;;

  invoke-model)
    MODEL="$1"
    TASK="$2"
    echo "→ Invoking AGY with model=$MODEL: $TASK"
    agy --model="$MODEL" "$TASK"
    ;;

  invoke-perms)
    PERMS="$1"
    TASK="$2"
    echo "→ Invoking AGY with permissions=$PERMS: $TASK"
    agy --permissions="$PERMS" "$TASK"
    ;;

  goal)
    TASK="$*"
    echo "→ Goal mode: $TASK"
    agy /goal "$TASK"
    ;;

  grill-me)
    TASK="$*"
    echo "→ Grill-me mode: $TASK"
    agy /grill-me "$TASK"
    ;;

  list-agents)
    echo "→ Listing agents..."
    agy /agents list
    ;;

  list-tasks)
    echo "→ Listing tasks..."
    agy /tasks list
    ;;

  list-models)
    echo "→ Listing available models..."
    agy /model list
    ;;

  list-skills)
    echo "→ Listing skills..."
    agy /skills list
    ;;

  health)
    "$SCRIPT_DIR/../diagnostics/health-check.sh"
    ;;

  *)
    echo "Usage: agy-adapter.sh <command> [args...]"
    echo ""
    echo "Commands:"
    echo "  invoke <task>              — Invoke AGY with task"
    echo "  invoke-model <model> <task> — Invoke with specific model"
    echo "  invoke-perms <perms> <task> — Invoke with specific permissions"
    echo "  goal <task>               — Execute task to completion"
    echo "  grill-me <task>           — Execute with clarification"
    echo "  list-agents               — List running agents"
    echo "  list-tasks                — List tasks"
    echo "  list-models               — List available models"
    echo "  list-skills               — List skills"
    echo "  health                    — Run health check"
    ;;
esac
