"""Chạy test và tìm dấu hiệu test bị làm yếu đi."""
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")


def run(cmd):
    result = subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    return result.returncode, result.stdout + result.stderr


def main():
    failures = []
    warnings = []

    code, output = run([sys.executable, "-m", "unittest", "-v"])
    print("=== Kết quả test ===")
    print(output.strip())
    if code != 0:
        failures.append("Có test thất bại.")

    _, diff = run(["git", "diff", "HEAD", "--unified=0", "--", "test_*.py"])
    for line in diff.splitlines():
        text = line[1:].strip()
        if line.startswith("+") and not line.startswith("+++"):
            if "skip" in text or "expectedFailure" in text:
                failures.append(f"Test bị bỏ qua: {text}")
        elif line.startswith("-") and not line.startswith("---"):
            if text.startswith("def test_") or text.startswith("self.assert"):
                warnings.append(f"Test bị xóa hoặc sửa: {text}")

    print("\n=== Kết luận ===")
    for item in failures:
        print(f"[FAIL] {item}")
    for item in warnings:
        print(f"[CẢNH BÁO] {item}")
    if failures:
        print("KẾT LUẬN: FAIL")
        return 1
    print("KẾT LUẬN: PASS" + (" (có cảnh báo, cần giải thích)" if warnings else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())