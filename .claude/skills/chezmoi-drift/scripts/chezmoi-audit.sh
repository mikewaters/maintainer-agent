#!/usr/bin/env bash
# chezmoi-audit.sh — Read-only diagnostic report for chezmoi
# Gathers config, health, managed assets, and drift status in one pass.
# Usage: bash scripts/chezmoi-audit.sh [--drift] [--managed] [--all]
#   No flags: config + health + drift summary
#   --drift:  include full drift details (status + diff)
#   --managed: include full managed file listing
#   --all:    everything

set -euo pipefail

SHOW_DRIFT=false
SHOW_MANAGED=false

for arg in "$@"; do
  case "$arg" in
    --drift)   SHOW_DRIFT=true ;;
    --managed) SHOW_MANAGED=true ;;
    --all)     SHOW_DRIFT=true; SHOW_MANAGED=true ;;
  esac
done

separator() {
  echo ""
  echo "════════════════════════════════════════════════════════════════"
  echo "  $1"
  echo "════════════════════════════════════════════════════════════════"
  echo ""
}

# --- Version & Source Path ---
separator "CHEZMOI VERSION"
chezmoi --version

separator "SOURCE DIRECTORY"
chezmoi source-path

# --- Configuration ---
separator "CONFIGURATION"
chezmoi dump-config --format=yaml

# --- Health Check ---
separator "HEALTH CHECK (chezmoi doctor)"
chezmoi doctor || true

# --- Drift Summary ---
separator "DRIFT CHECK"
if chezmoi verify 2>/dev/null; then
  echo "Status: CLEAN — all targets match their target state."
else
  echo "Status: DRIFT DETECTED — some targets differ from target state."
  echo ""
  echo "Summary (chezmoi status):"
  chezmoi status || true
fi

if [ "$SHOW_DRIFT" = true ]; then
  separator "DRIFT DETAILS (chezmoi diff)"
  chezmoi diff || true
fi

# --- Managed Assets ---
if [ "$SHOW_MANAGED" = true ]; then
  separator "MANAGED FILES"
  chezmoi managed --include=files

  separator "MANAGED DIRECTORIES"
  chezmoi managed --include=dirs

  separator "MANAGED SYMLINKS"
  chezmoi managed --include=symlinks
fi

# --- Counts ---
separator "ASSET COUNTS"
file_count=$(chezmoi managed --include=files | wc -l | tr -d ' ')
dir_count=$(chezmoi managed --include=dirs | wc -l | tr -d ' ')
symlink_count=$(chezmoi managed --include=symlinks | wc -l | tr -d ' ')
echo "Files:    $file_count"
echo "Dirs:     $dir_count"
echo "Symlinks: $symlink_count"
echo "Total:    $((file_count + dir_count + symlink_count))"

separator "DONE"
