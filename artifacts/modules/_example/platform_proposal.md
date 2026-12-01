# Đề xuất nền tảng

File tạm. Chỉ tồn tại khi bốn dòng runtime, database, api, auth chưa `accepted`. Sau khi user chấp nhận, host ghi vào `platform_decisions.md` và xóa file này.

Giữ ở thư mục example để thấy vị trí. Job đã `completed` thì không còn file này.

## Runtime

Đề xuất Node.js 22. Loại Bun vì đội chưa vận hành runtime đó.

## Database

Đề xuất PostgreSQL 16. Loại MySQL vì cần ràng buộc khóa ngoại và `timestamptz` thống nhất.

## API

Đề xuất REST JSON. Loại GraphQL vì các phân hệ giao tiếp bằng tài nguyên ổn định, không cần đồ thị truy vấn tự do.

## Auth

Đề xuất JWT. Loại session cookie phía server vì các phân hệ gọi nhau qua API, không chung một phiên trình duyệt.

Conflicts: None
