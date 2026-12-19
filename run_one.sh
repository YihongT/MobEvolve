#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ $# == 0 ]]; then
  python3 evolve.py
else
  python3 evolve.py --run-id "$1"
fi
