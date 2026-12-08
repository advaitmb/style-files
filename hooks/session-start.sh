#!/usr/bin/env bash
# Emit guide/CORE.md as SessionStart additionalContext.
# If AGENT_WRITING_RECORD names a training record file, also ask the agent to log the user's
# reactions to its writing there.
set -euo pipefail
ROOT="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
python3 - "$ROOT" <<'PY'
import json
import os
import sys

root = sys.argv[1]
with open(os.path.join(root, "guide", "CORE.md")) as f:
    text = f.read().replace("{{ROOT}}", root)
record = os.environ.get("AGENT_WRITING_RECORD")
if record:
    text += (
        "\n## Feedback on your writing\n\n"
        "When the user reacts to something you wrote, whether a correction, a complaint, or praise "
        f"for a specific choice, add an entry to the training record at {record} that quotes their "
        "words, in the format that file uses. Change the guide itself only when the user approves.\n"
    )
print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}))
PY
