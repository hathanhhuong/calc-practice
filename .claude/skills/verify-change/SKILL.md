---
name: verify-change
description: Kiểm tra một thay đổi code đã thực sự xong chưa. Dùng ngay sau khi thêm tính năng, sửa lỗi hoặc refactor trong dự án này, trước khi báo là đã xong.
---

# Kiểm tra thay đổi

1. Chạy `python .claude/skills/verify-change/scripts/check.py`.
2. Đọc `git diff HEAD` và `git status`. Liệt kê file bị sửa ngoài yêu cầu.
3. Nếu script cảnh báo có test bị xóa hoặc sửa, giải thích vì sao từng thay đổi là cần thiết. Nếu không giải thích được, khôi phục test đó.
4. Báo cáo theo mẫu:
   - KẾT LUẬN: PASS hoặc FAIL
   - Bằng chứng: dán phần kết luận của script
   - File đã đổi và lý do

Không báo PASS khi chưa chạy script. Các dấu hiệu test bị làm yếu đi được mô tả trong [reference.md](reference.md).