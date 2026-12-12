"""Lấy danh sách hàm trong calc.py dưới dạng dữ liệu có cấu trúc."""
import json
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")

schema = {
    "type": "object",
    "properties": {
        "functions": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["functions"],
}

result = subprocess.run(
    [
        shutil.which("claude"), "-p",
        "Liệt kê tên các hàm được định nghĩa trong calc.py",
        "--output-format", "json",
        "--json-schema", json.dumps(schema),
    ],
    capture_output=True, text=True, encoding="utf-8",
)

data = json.loads(result.stdout)
functions = data["structured_output"]["functions"]

print(f"Tìm thấy {len(functions)} hàm:")
for name in functions:
    print(" -", name)