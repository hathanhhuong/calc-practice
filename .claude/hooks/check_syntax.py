"""Sau khi Claude sửa file .py: ghi log và kiểm tra cú pháp."""
import json
import subprocess
import sys

sys.stdin.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

data = json.load(sys.stdin)
path = data.get("tool_input", {}).get("file_path", "")

with open(".claude/hooks/edit-log.txt", "a", encoding="utf-8") as log:
    log.write(path + "\n")

if not path.endswith(".py"):
    sys.exit(0)

result = subprocess.run(
    [sys.executable, "-m", "py_compile", path], capture_output=True, text=True
)
if result.returncode != 0:
    print("Lỗi cú pháp sau khi sửa:\n" + result.stderr, file=sys.stderr)
    sys.exit(2)

sys.exit(0)