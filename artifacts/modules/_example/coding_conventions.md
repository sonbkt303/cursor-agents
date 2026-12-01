# Quy ước code

Cẩm nang cho người implement. Pipeline thiết kế phân hệ không đọc, không viết, và không chấm file này.

Hợp đồng ghép nối nằm ở [`platform_decisions.md`](platform_decisions.md). File này chỉ mô tả cách viết code.

## Đặt tên

- Bảng PostgreSQL: `snake_case`, số nhiều (`users`, `role_permissions`).
- Cột: `snake_case`. Khóa chính tên `id`. Khóa ngoại tên `<bảng_số_ít>_id`.
- Route REST: danh từ số nhiều, chữ thường (`/users`, `/roles`).
- Mã lỗi: `snake_case` có tiền tố phân hệ (`auth.invalid_credentials`).

## Cây thư mục mã nguồn

```text
src/
  modules/
    auth-rbac/
      auth/
      permission/
  shared/
```

Một feature thiết kế (`features/auth/feature.md`) tương ứng một thư mục mã `auth/`. Không tạo thư mục mã cho feature hoãn.

## Lỗi, log, test

- Trả lỗi theo envelope P-error. Không trả stack ra client.
- Log có `request_id`. Không log mật khẩu, refresh token, hoặc khóa ký.
- Test một feature nằm cạnh thư mục feature đó. Test hợp đồng API là test tích hợp, không mock database khi kiểm tra ràng buộc khóa.
