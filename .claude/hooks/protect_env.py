"""Chặn Claude sửa file .env."""
import json
import sys

sys.stdin.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

data = json.load(sys.stdin)
path = data.get("tool_input", {}).get("file_path", "").replace("\\", "/")

if path == ".env" or path.endswith("/.env"):
    print("Không được sửa .env. Hãy hỏi người dùng nếu cần đổi cấu hình.", file=sys.stderr)
    sys.exit(1)

sys.exit(0)