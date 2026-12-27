#!/bin/sh
# Blocks any command that contains "rm -rf". Claude Code sends the command as JSON on standard input.
if python3 -c 'import sys, json; sys.exit(0 if "rm -rf" in json.load(sys.stdin).get("tool_input", {}).get("command", "") else 1)'; then
  echo "Blocked by a hook: rm -rf is not allowed in this project." >&2
  exit 2
fi
exit 0
