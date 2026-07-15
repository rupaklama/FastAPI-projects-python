#!/usr/bin/env bash
set -euo pipefail

# Run tests with coverage and generate terminal + HTML reports.
# Usage:
#   ./check_coverage.sh
#   ./check_coverage.sh --open

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT_DIR"

if [[ -f ".venv/bin/activate" ]]; then
  # shellcheck disable=SC1091
  . .venv/bin/activate
fi

pytest \
  --cov=. \
  --cov-report=term-missing \
  --cov-report=html

echo "Coverage HTML report: $ROOT_DIR/htmlcov/index.html"

if [[ "${1:-}" == "--open" ]]; then
  open "$ROOT_DIR/htmlcov/index.html"
fi
