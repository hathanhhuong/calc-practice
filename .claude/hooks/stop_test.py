"""Không cho Claude kết thúc lượt khi test đang lỗi."""
import json
import subprocess
import sys

sys.stdin.reconfigure(encoding="utf-8")
json.load(sys.stdin)

result = subprocess.run(
    [sys.executable, "-m", "unittest"],
    capture_output=True, text=True, encoding="utf-8", errors="replace",
)

if result.returncode != 0:
    tail = "\n".join((result.stdout + result.stderr).splitlines()[-50:])
    print(json.dumps({
        "decision": "block",
        "reason": "Test đang lỗi, hãy sửa trước khi dừng:\n" + tail,
    }))

sys.exit(0)