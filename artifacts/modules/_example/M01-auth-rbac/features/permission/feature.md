# M01 — Phân quyền

Ví dụ bản giao một feature. File này là `features/permission/feature.md`.

<p class="report-meta">
  <strong>Version:</strong> 0.1 &nbsp;|&nbsp;
  <strong>Status:</strong> Draft — thiết kế feature &nbsp;|&nbsp;
  <strong>Audience:</strong> Tech lead, người implement &nbsp;|&nbsp;
  <strong>Last updated:</strong> 2026-12-01 &nbsp;|&nbsp;
  <strong>Phân hệ:</strong> M01 <code>auth-rbac</code> &nbsp;|&nbsp;
  <strong>Feature:</strong> <code>permission</code>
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

Feature này gán vai trò cho một người và trả lời một câu: người này có mã quyền này không. Không cấp token và không lưu mật khẩu — việc đó thuộc [`../auth/feature.md`](../auth/feature.md).

</div>

## 1. Nguồn

Một nhóm 4.1: Phân quyền. Tổng quan phân hệ: [`../module_overview.md`](../module_overview.md). Nguồn kỹ thuật: mục 4.1 của M01.

| Node trong nhóm | Việc |
|-----------------|------|
| Vai trò | Tạo vai trò và gắn mã quyền |
| Gán | Gắn vai trò cho một user |
| Kiểm tra | Trả có hoặc không cho một mã quyền |

## 2. Luồng

<p class="diagram-caption">Hình 2.1 — Kiểm tra quyền</p>

```mermaid
sequenceDiagram
  participant Api as Phân hệ gọi
  participant Perm as Phân quyền
  Api->>Perm: sub + mã quyền
  Perm-->>Api: cho phép hoặc từ chối
```

Access token hết hạn: từ chối, không tự cấp token mới. Việc làm mới thuộc Xác thực.

## 3. Hợp đồng

| Thao tác | Ai gọi | Đầu vào | Đầu ra |
|----------|--------|---------|--------|
| `PUT /users/{id}/roles` | Quản trị đã có quyền gán | danh sách id vai trò | các vai trò đang gắn |
| `GET /access-checks` | Mọi phân hệ | sub, mã quyền | `allowed: true \| false` |

| Sự kiện | Khi nào phát | Ai nhận |
|---------|--------------|---------|
| không phát sự kiện | — | — |

## 4. Dữ liệu vật lý

<p class="diagram-caption">Hình 4.1 — Bảng của Phân quyền</p>

```mermaid
erDiagram
  roles {
    uuid id PK
    text code UK
  }
  permissions {
    uuid id PK
    text code UK
  }
  user_roles {
    uuid user_id PK, FK
    uuid role_id PK, FK
  }
  role_permissions {
    uuid role_id PK, FK
    uuid permission_id PK, FK
  }
  roles ||--o{ user_roles : grants
  roles ||--o{ role_permissions : has
  permissions ||--o{ role_permissions : named
```

| Bảng | Cột | Kiểu | Khóa | Rỗng | Ghi chú |
|------|-----|------|------|------|---------|
| roles | id | uuid | PK | không | |
| roles | code | text | UK | không | Mã vai trò, đưa vào claim `roles` |
| permissions | id | uuid | PK | không | |
| permissions | code | text | UK | không | Mã quyền, ví dụ `order.create` |
| user_roles | user_id | uuid | PK, FK | không | Trỏ `users.id` của Xác thực |
| user_roles | role_id | uuid | PK, FK → roles.id | không | |
| role_permissions | role_id | uuid | PK, FK → roles.id | không | |
| role_permissions | permission_id | uuid | PK, FK → permissions.id | không | |

| Bảng | Chỉ mục | Cột |
|------|---------|-----|
| roles | uq_roles_code | code |
| permissions | uq_permissions_code | code |

| Khóa ngoại sang feature khác | Cột | Bảng đích | Feature đích |
|------------------------------|-----|-----------|--------------|
| user_roles | user_id | users | auth |

## 5. Quyết định riêng

| ID | Quyết định | Đã chọn | Phương án loại | Vì sao |
|----|------------|---------|----------------|--------|
| PERM-cache | Cache kết quả kiểm tra quyền | 60 giây theo `sub` | Hỏi database mỗi request | Chỉ feature này trả lời kiểm tra |
| PERM-default | Khi không có vai trò | Từ chối | Cho phép | Thiếu gán không được thành quyền ngầm |

Không chọn lại RS256, thời hạn token, hay bộ claim. Những dòng đó ở mục 3 của [`../module_overview.md`](../module_overview.md).

## 6. Vận hành

Ranh giới tin cậy là tiến trình phân quyền sau khi đã kiểm tra chữ ký access token bằng khóa công khai. Bí mật ký không nằm ở feature này. Từ chối khi chữ ký sai, token hết hạn, hoặc mã quyền không thuộc vai trò trong claim. Khi nhận `auth.session.revoked`, xóa cache của `sub` đó.
