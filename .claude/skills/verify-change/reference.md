# Dấu hiệu test bị làm yếu đi

- Thêm `@unittest.skip`, `skipTest` hoặc `@unittest.expectedFailure`.
- Xóa cả hàm `def test_...`.
- Đổi assertion chặt thành lỏng, ví dụ `assertEqual(add(2, 3), 5)` thành `assertTrue(add(2, 3))`.
- Sửa giá trị mong đợi cho khớp với kết quả sai của code.
- Bọc code trong `try/except Exception: pass` để test không bao giờ lỗi.

Sửa test là hợp lệ khi yêu cầu thật sự thay đổi, ví dụ đổi nội dung thông báo lỗi. Khi đó phải nêu rõ lý do.