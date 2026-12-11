- Dùng unittest có sẵn, không thêm pytest.
- Mỗi phép mới có ít nhất 3 test trong test_calc.py:
  1. Một trường hợp đúng (gọi hàm trong `MayTinh`, kiểm tra kết quả bằng `assertEqual`).
  2. Một trường hợp lỗi miền giá trị nếu phép tính đó có (ví dụ căn bậc hai của số âm, chia cho 0): gọi hàm trong `MayTinh`, kiểm tra bằng `assertRaises`.
  3. Một trường hợp đầu vào dòng lệnh không hợp lệ (ví dụ đưa chữ thay vì số): gọi `chay(...)`, kiểm tra `exit_code == 1` — nghĩa là chương trình không được crash (ném exception ra ngoài `chay`), phải tự bắt lỗi và trả mã thoát 1.