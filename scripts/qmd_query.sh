#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 1 ]; then
  echo "Usage: scripts/qmd_query.sh '<query>'" >&2
  exit 1
fi

qmd query "$*"
