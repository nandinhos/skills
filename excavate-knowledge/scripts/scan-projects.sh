#!/usr/bin/env bash
# Escavação: descobre fontes de conhecimento na pasta de projetos.
# Uso: scan-projects.sh [DIR]  (default: ~/projects)
# Saída: linhas "CATEGORIA<TAB>CAMINHO" — determinístico, para o agente classificar depois.
set -euo pipefail

ROOT="${1:-$HOME/projects}"
[ -d "$ROOT" ] || { echo "ERRO: diretório não encontrado: $ROOT" >&2; exit 1; }

emit() { # categoria, pattern find
  local cat="$1"; shift
  find "$ROOT" -maxdepth 4 \( -path '*/vendor/*' -o -path '*/node_modules/*' -o -path '*/.git/*' \) -prune -o \
    "$@" -print 2>/dev/null | while read -r f; do printf '%s\t%s\n' "$cat" "$f"; done
}

# --- Conhecimento / lições / troubleshooting ---
emit lesson         -type f -iname 'LESSONS.md'
emit lesson         -type f -iname 'LICOES*.md'
emit troubleshooting -type f -iname 'TROUBLESHOOTING.md'
emit note           -type f -iname 'NOTES.md'
emit devorq_lesson  -type f -path '*/.devorq/state/lessons/*.json'
emit doc            -type f -path '*/docs/*.md'
emit readme         -type f -iname 'README.md'

# --- Padrões / convenções de código ---
emit convention     -type f \( -iname 'CONVENTIONS.md' -o -iname 'STANDARDS.md' -o -iname 'PATTERNS.md' -o -iname 'CONTRIBUTING.md' \)
emit editorconfig   -type f -iname '.editorconfig'
emit linter         -type f \( -iname 'pint.json' -o -iname '.php-cs-fixer*' -o -iname '.eslintrc*' -o -iname 'phpstan.neon*' \)

# --- Configurações de harness ---
emit harness_claude -type f -iname 'CLAUDE.md'
emit harness_mcp    -type f -iname '.mcp.json'

# --- Harness global do usuário (fora de ~/projects) ---
for g in "$HOME/.claude/CLAUDE.md" "$HOME/.claude/settings.json" "$HOME/.claude/keybindings.json"; do
  [ -f "$g" ] && printf 'harness_global\t%s\n' "$g"
done

exit 0
