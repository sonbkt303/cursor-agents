# M01 — Xác thực

Ví dụ bản giao một feature. Writer thật dán CSS từ `templates/document-style.md`. File này là `features/auth/feature.md`.

<p class="report-meta">
  <strong>Version:</strong> 0.1 &nbsp;|&nbsp;
  <strong>Status:</strong> Draft — thiết kế feature &nbsp;|&nbsp;
  <strong>Audience:</strong> Tech lead, người implement &nbsp;|&nbsp;
  <strong>Last updated:</strong> 2026-12-01 &nbsp;|&nbsp;
  <strong>Phân hệ:</strong> M01 <code>auth-rbac</code> &nbsp;|&nbsp;
  <strong>Feature:</strong> <code>auth</code>
</p>

## Mục lục

- [Tóm tắt](#tóm-tắt)
- [1. Nguồn](#1--nguồn)
- [2. Luồng](#2--luồng)
- [3. Hợp đồng](#3--hợp-đồng)
- [4. Dữ liệu vật lý](#4--dữ-liệu-vật-lý)
- [5. Quyết định riêng](#5--quyết-định-riêng)
- [6. Vận hành](#6--vận-hành)

## Tóm tắt

<div class="conclusion-panel">

Feature này chứng thực một người và cấp cặp token. Không gán vai trò và không trả lời «có quyền không» — việc đó thuộc [`../permission/feature.md`](../permission/feature.md). Không ghi nhật ký giám sát — nhóm đó đang hoãn.

</div>

## 1. Nguồn

Một nhóm 4.1: Xác thực. Tổng quan phân hệ: [`../module_overview.md`](../module_overview.md). Nguồn kỹ thuật: mục 4.1 của M01.

| Node trong nhóm | Việc |
|-----------------|------|
| Đăng nhập | Nhận định danh và mật khẩu, cấp access và refresh |
| Mật khẩu | Đổi mật khẩu khi biết mật khẩu hiện tại |
| Phiên | Thu hồi refresh token |

## 2. Luồng

<p class="diagram-caption">Hình 2.1 — Đăng nhập</p>

```mermaid
sequenceDiagram
  participant Client
  participant Auth
  participant Db
  Client->>Auth: định danh + mật khẩu
  Auth->>Db: đọc users và credentials
  Auth-->>Client: access token và refresh token
```

Sai mật khẩu: trả `auth.invalid_credentials`, không nói định danh có tồn tại hay không. Sai năm lần trong mười lăm phút thì khóa đăng nhập của định danh đó.

## 3. Hợp đồng

| Thao tác | Ai gọi | Đầu vào | Đầu ra |
|----------|--------|---------|--------|
| `POST /sessions` | Ứng dụng người dùng | định danh, mật khẩu | access token, refresh token |
| `POST /sessions/refresh` | Ứng dụng người dùng | refresh token | access token, refresh token mới |
| `DELETE /sessions/{id}` | Chủ phiên | id phiên | không thân |
| `POST /password` | Chủ tài khoản | mật khẩu hiện tại, mật khẩu mới | không thân |

| Sự kiện | Khi nào phát | Ai nhận |
|---------|--------------|---------|
| `auth.session.revoked` | Thu hồi refresh token | Phân quyền, để bỏ cache quyết định của `sub` đó |

## 4. Dữ liệu vật lý

<p class="diagram-caption">Hình 4.1 — Bảng của Xác thực</p>

```mermaid
erDiagram
  users {
    uuid id PK
    text login UK
    timestamptz disabled_at
  }
  credentials {
    uuid user_id PK, FK
    text password_hash
  }
  refresh_tokens {
    uuid id PK
    uuid user_id FK
    timestamptz expires_at
    timestamptz revoked_at
  }
  users ||--|| credentials : has
  users ||--o{ refresh_tokens : has
```

| Bảng | Cột | Kiểu | Khóa | Rỗng | Ghi chú |
|------|-----|------|------|------|---------|
| users | id | uuid | PK | không | P-id, UUID v7 |
| users | login | text | UK | không | Định danh đăng nhập |
| users | disabled_at | timestamptz | | có | Có giá trị thì không cấp token |
| credentials | user_id | uuid | PK, FK → users.id | không | Một mật khẩu hiện hành |
| credentials | password_hash | text | | không | Chỉ chuỗi băm |
| refresh_tokens | id | uuid | PK | không | |
| refresh_tokens | user_id | uuid | FK → users.id | không | |
| refresh_tokens | expires_at | timestamptz | | không | Theo M01-refresh-ttl |
| refresh_tokens | revoked_at | timestamptz | | có | |

| Bảng | Chỉ mục | Cột |
|------|---------|-----|
| users | uq_users_login | login |
| refresh_tokens | ix_refresh_tokens_user | user_id |

| Khóa ngoại sang feature khác | Cột | Bảng đích | Feature đích |
|------------------------------|-----|-----------|--------------|
| không có | — | — | — |

`user_roles.user_id` trỏ về `users.id` và được khai ở [`../permission/feature.md`](../permission/feature.md), vì Phân quyền sở hữu bảng đó.

## 5. Quyết định riêng

Chỉ việc riêng feature này. Không lặp thuật toán ký, thời hạn token, hay bộ claim đã chốt ở mục 3 của overview.

| ID | Quyết định | Đã chọn | Phương án loại | Vì sao |
|----|------------|---------|----------------|--------|
| AUTH-hash | Băm mật khẩu | Argon2id | bcrypt | Chỉ feature này lưu mật khẩu |
| AUTH-lockout | Khóa sau sai mật khẩu | 5 lần / 15 phút | Khóa vĩnh viễn đến khi admin mở | Cửa sổ ngắn, tự hết hạn |
| AUTH-rotate | Refresh token dùng một lần | Có, cấp token mới và thu hồi token cũ | Giữ một refresh đến hết hạn | Token bị lấy cắp thì lần dùng sau bị từ chối |

## 6. Vận hành

Ranh giới tin cậy là tiến trình xác thực. Mật khẩu thô và khóa riêng RS256 không ra khỏi tiến trình đó. Khóa riêng nằm ở bộ quản lý bí mật (M01-key). Từ chối đăng nhập khi `disabled_at` có giá trị, khi mật khẩu sai, hoặc khi refresh token đã thu hồi hay hết hạn.
