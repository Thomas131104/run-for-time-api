# 🏃‍♂️ Member Resource – Đấu Trường Gia Tốc API

Đây là resource quản lý thông tin người chơi trong một chương trình truyền hình mô phỏng, được xây dựng bằng **Flask-RESTful** và **SQLAlchemy**, có tích hợp **Redis cache** để tối ưu hiệu năng.

---

## 📦 Mô tả hệ thống

### 🔹 Mô hình dữ liệu: `MemberModel`

| Trường | Kiểu dữ liệu | Mô tả |
|--------|--------------|------|
| `id` | `int` | ID tự động tăng |
| `name` | `str` | Tên thật của người chơi |
| `nickname` | `str` | Tên trong chương trình |
| `role` | `enum` | CAST hoặc GUEST |
| `job` | `List[str]` | Danh sách nghề nghiệp |
| `status` | `bool` | True nếu còn tham gia |
| `team` | `enum` | BLUE hoặc ORANGE |

---

## 🚀 Các endpoint API

### `POST /members`

Tạo mới một member.

- Kiểm tra trùng nickname qua cache và DB
- Chuẩn hóa nickname
- Validate dữ liệu đầu vào
- Ghi vào DB và cache

📥 Body mẫu:

```json
{
  "name": "Nguyễn Văn A",
  "nickname": "ABCD",
  "role": "CAST",
  "job": ["Rapper", "Singer"],
  "team": "BLUE"
}
```

### `GET /members`: 

Truy xuất toàn bộ danh sách member.

### `GET /members/<member_id>`

Truy xuất thông tin chi tiết của một member theo ID.

### `PUT /members/<member_id>`: 

Cập nhật thông tin một member.

- Kiểm tra trùng nickname
- Validate dữ liệu
- Cập nhật DB và cache

📥 Body mẫu:

```json
{
  "name": "Nguyễn Văn A",
  "nickname": "ABCD",
  "role": "CAST",
  "job": ["Rapper", "Streamer"],
  "team": "BLUE"
}
```

### `DELETE /members/<member_id>`

Xóa một member khỏi hệ thống.

- Xóa khỏi DB
- Xóa khỏi cache

--- 

### 🧠 Các tính năng nổi bật

✅ Tích hợp cache để tăng tốc truy vấn và kiểm tra trùng lặp

✅ Chuẩn hóa nickname để tránh sai lệch dữ liệu

✅ Enum rõ ràng cho role và team để đảm bảo tính nhất quán

✅ Tách riêng logic validate và normalize để dễ bảo trì

---

### 📁 Cấu trúc file liên quan

`MemberModel` – Định nghĩa bảng dữ liệu

`MemberResource` – Xử lý các phương thức HTTP

`validate_member_post`, `validate_member_put` – Kiểm tra dữ liệu đầu vào

`normalize_nickname` – Chuẩn hóa nickname

`InterfaceResource` – Lớp cha hỗ trợ trả response chuẩn

---

### 🏁 Ghi chú triển khai

Cần khởi tạo database và chạy migrate trước khi sử dụng

Redis phải được cài và chạy để cache hoạt động

Tích hợp với Flask app bằng cách đăng ký blueprint member_app

## 📄 Ghi chú học thuật

Dự án này được thực hiện bởi cá nhân với mục đích học tập và mô phỏng kỹ thuật backend. Dữ liệu được xây dựng thủ công dựa trên nội dung công khai từ một chương trình truyền hình thực tế. Không sử dụng hình ảnh, video, hoặc nội dung bản quyền. Không đại diện cho bất kỳ chương trình chính thức nào.
