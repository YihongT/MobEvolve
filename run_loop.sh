#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ $# != 2 || "$1" != --max || ! "$2" =~ ^[1-9][0-9]*$ ]]; then
  echo "Usage: ./run_loop.sh --max N  (sends context to the configured Codex agent)" >&2
  exit 2
fi
command -v codex >/dev/null || { echo "Codex CLI required for automatic edits." >&2; exit 2; }
if [[ ! -f NEXT_ROUND.md ]]; then
  python3 evolve.py
fi
for ((i=1; i<=$2; i++)); do
  echo "Proposal $i of $2"
  python3 -c 'from evolve import agent_round; agent_round()'
done
python3 report.py --text
