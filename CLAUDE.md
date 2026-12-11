# calc-practice
Máy tính dòng lệnh viết bằng Python, không dùng thư viện ngoài.

## Lệnh
- Chạy test: `python -m unittest -v`

## Quy ước
- Mỗi phép tính là một hàm riêng trong calc.py, tên tiếng Anh viết thường, ví dụ `subtract`.
- Đầu vào không hợp lệ: in thông báo lỗi tiếng Việt và trả mã thoát 1, không để chương trình crash.
- Mỗi phép mới có ít nhất 2 test trong test_calc.py: một trường hợp đúng và một trường hợp lỗi.
- Dùng unittest có sẵn, không thêm pytest.
- Chạy toàn bộ test và cho xem kết quả trước khi báo đã xong.