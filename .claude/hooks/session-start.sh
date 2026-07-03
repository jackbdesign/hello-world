#!/bin/bash
set -euo pipefail

# Only needed in remote (Claude Code on the web) sessions; local devs
# manage their own virtualenv.
if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

cd "$CLAUDE_PROJECT_DIR"

# Install the package (editable) plus pytest and ruff. Idempotent: pip
# skips anything already satisfied, so cached containers start fast.
python3 -m pip install --quiet -e ".[dev]"

# The container ships a standalone pytest in ~/.local/bin that can't see
# this project's packages. Put pip's bin dir first so `pytest` finds them.
if [ -n "${CLAUDE_ENV_FILE:-}" ]; then
  echo 'export PATH="/usr/local/bin:$PATH"' >> "$CLAUDE_ENV_FILE"
fi
