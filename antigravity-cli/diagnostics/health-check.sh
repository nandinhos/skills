#!/usr/bin/env bash
# diagnostics/health-check.sh — Verifica saúde do ambiente agy

set -euo pipefail

echo "=========================================="
echo "  ANTIGRAVITY-CLI HEALTH CHECK"
echo "=========================================="
echo ""

ERRORS=0

echo "[1/6] Checking agy installation..."
if command -v agy &> /dev/null; then
  AGY_VERSION=$(agy --version 2>&1 || echo "unknown")
  echo "  ✓ agy found: $AGY_VERSION"
else
  echo "  ✗ agy not found in PATH"
  ERRORS=$((ERRORS + 1))
fi

echo ""
echo "[2/6] Checking configuration..."
if [[ -d "${HOME}/.gemini/antigravity-cli" ]]; then
  echo "  ✓ Config dir exists: ~/.gemini/antigravity-cli"
else
  echo "  ✗ Config dir not found"
  ERRORS=$((ERRORS + 1))
fi

echo ""
echo "[3/6] Checking permissions..."
PERMS_OUTPUT=$(agy /permissions 2>&1 || echo "unable to check")
if [[ "$PERMS_OUTPUT" != "unable to check" ]]; then
  echo "  ✓ Permissions accessible"
else
  echo "  ⚠ Unable to verify permissions"
fi

echo ""
echo "[4/6] Checking available models..."
MODELS=$(agy /model list 2>&1 || echo "unable to list")
if [[ "$MODELS" != "unable to list" ]]; then
  echo "  ✓ Models available"
else
  echo "  ⚠ Unable to list models"
fi

echo ""
echo "[5/6] Checking MCP servers..."
MCP_OUTPUT=$(agy /mcp list 2>&1 || echo "unable to list")
if [[ "$MCP_OUTPUT" != "unable to list" ]]; then
  echo "  ✓ MCP servers accessible"
else
  echo "  ⚠ No MCP servers configured or unable to list"
fi

echo ""
echo "[6/6] Checking skills..."
SKILLS_OUTPUT=$(agy /skills list 2>&1 || echo "unable to list")
if [[ "$SKILLS_OUTPUT" != "unable to list" ]]; then
  echo "  ✓ Skills accessible"
else
  echo "  ⚠ No skills available or unable to list"
fi

echo ""
echo "=========================================="
if [[ $ERRORS -eq 0 ]]; then
  echo "  ✓ HEALTH CHECK PASSED"
else
  echo "  ✗ HEALTH CHECK FAILED — $ERRORS error(s)"
fi
echo "=========================================="
