## 1. Cài đặt thư viện

```bash
pip install -r requirements.txt
```
## 2. Cấu hình Database (PostgreSQL)

- Mở **pgAdmin 4**, tạo một Database mới đặt tên là `authdb`.
- Mở **Query Tool** trên `authdb` và chạy đoạn lệnh SQL sau để tạo bảng:

```sql
CREATE TABLE users (
    id VARCHAR(50) PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);
```

Lưu ý: Vui lòng cập nhật lại thông tin user và password của PostgreSQL ở file data_manager.py cho khớp với máy bạn.

## 3. Cấu hình kết nối

File `data_manager.py` đã được thiết lập sẵn cấu hình với mật khẩu là `123`.
Nếu máy bạn dùng mật khẩu khác, vui lòng đổi lại trong đoạn code sau:

```python
DB_CONFIG = {
    "dbname": "authdb",
    "user": "postgres",
    "password": "123",
    "host": "localhost",
    "port": "5432"
}
```

## 4. Khởi chạy Server

Mở Terminal và chạy lệnh:

```bash
python app.py
```

Server sẽ hoạt động tại địa chỉ: `http://127.0.0.1:5000`

---

## Hướng dẫn test API (Bằng Postman)

| Phương thức | Đường dẫn (URL)          | Chức năng              | Dữ liệu gửi đi (Body / Auth)                          |
| :---------- | :----------------------- | :--------------------- | :--------------------------------------------- |
| **POST**    | `/api/auth/register`     | Đăng ký tài khoản mới  | JSON: `{"username": "...", "password": "..."}` |
| **POST**    | `/api/auth/login`        | Đăng nhập lấy Token    | JSON: `{"username": "...", "password": "..."}` |
| **GET**     | `/api/auth/me`           | Xem thông tin cá nhân  | Header: Authorization: Bearer <token>          |
