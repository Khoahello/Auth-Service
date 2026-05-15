## 1. Cài đặt thư viện

```bash
pip install -r requirements.txt
2. Cấu hình Database (PostgreSQL)
Tạo database tên là: authdb

Chạy lệnh SQL sau để tạo bảng:

SQL
CREATE TABLE users (
    id VARCHAR(50) PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);
Lưu ý: Vui lòng cập nhật lại thông tin user và password của PostgreSQL ở file data_manager.py cho khớp với máy mình.

3. Khởi chạy Server
Bash
python app.py
Server sẽ chạy ở: http://127.0.0.1:5000

4. Danh sách API để test (Postman)
Đăng ký: POST /api/auth/register (Body JSON: username, password)

Đăng nhập: POST /api/auth/login (Body JSON: username, password -> Trả về Token)

Lấy profile: GET /api/auth/me (Header Authorization: Bearer <token_ở_trên>)
```
