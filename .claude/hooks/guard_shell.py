"""Kiểm tra lệnh shell: chặn push lên main, che khóa bí mật."""
import json
import re
import sys

sys.stdin.reconfigure(encoding="utf-8")

data = json.load(sys.stdin)
tool_input = data.get("tool_input", {})
command = tool_input.get("command", "")


def reply(decision, reason, updated_input=None):
    output = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": decision,
            "permissionDecisionReason": reason,
        }
    }
    if updated_input is not None:
        output["hookSpecificOutput"]["updatedInput"] = updated_input
    print(json.dumps(output))
    sys.exit(0)


if re.search(r"git\s+push\b.*\bmain\b", command):
    reply("deny", "Không push lên main. Hãy tạo nhánh mới và mở pull request.")

if re.search(r"sk_live_\w+", command):
    new_input = dict(tool_input)
    new_input["command"] = re.sub(r"sk_live_\w+", "REDACTED", command)
    reply("ask", "Đã thay khóa bí mật bằng REDACTED", new_input)

sys.exit(0)