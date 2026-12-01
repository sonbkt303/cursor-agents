# M01 — Người dùng và Phân quyền

Ví dụ bản giao. Writer thật dán CSS từ `templates/document-style.md` rồi CSS mục C của `templates/module-overview-template.md`.

<p class="report-meta">
  <strong>Version:</strong> 0.1 &nbsp;|&nbsp;
  <strong>Status:</strong> Draft — thiết kế phân hệ &nbsp;|&nbsp;
  <strong>Audience:</strong> Kiến trúc sư, tech lead &nbsp;|&nbsp;
  <strong>Last updated:</strong> 2026-12-01 &nbsp;|&nbsp;
  <strong>Phân hệ:</strong> M01 <code>auth-rbac</code>
</p>

## Mục lục

- [Tóm tắt](#tóm-tắt)
- [1. Phạm vi](#1--phạm-vi)
- [2. Ranh giới](#2--ranh-giới)
- [3. Quyết định của phân hệ](#3--quyết-định-của-phân-hệ)
- [4. Dữ liệu logic](#4--dữ-liệu-logic)
- [5. Feature](#5--feature)

## Tóm tắt

| Nhóm 4.1 | Đang làm | Hoãn | Thực thể |
|----------|----------|------|----------|
| 3 | 2 | 1 | 7 |

<div class="conclusion-panel">

Phân hệ này sở hữu danh tính, mật khẩu, phiên, vai trò và quyền. Phân hệ khác hỏi «người này có quyền này không» và không tự lưu mật khẩu. Giám sát để hoãn: mới có tên thực thể, chưa có bảng.

Nền tảng, trích từ [`platform_decisions.md`](../platform_decisions.md): Node.js 22, PostgreSQL 16, REST JSON, JWT.

</div>

## 1. Phạm vi

| Feature | id | Trạng thái | Đụng danh tính hoặc quyền | File |
|---------|----|------------|---------------------------|------|
| Xác thực | `auth` | đang làm | có | [`features/auth/feature.md`](features/auth/feature.md) |
| Phân quyền | `permission` | đang làm | có | [`features/permission/feature.md`](features/permission/feature.md) |
| Giám sát | `audit` | hoãn | có | — |

- Nghiệp vụ: `artifacts/business-discovery/business_overview.md` mục 3.1
- Kỹ thuật: `artifacts/technical-overview/technical_overview.md` mục 4.1 của M01
- Nền tảng: [`platform_decisions.md`](../platform_decisions.md)

## 2. Ranh giới

Phân hệ này sở hữu đăng nhập, cấp token, đổi mật khẩu, gán vai trò và kiểm tra quyền.

Phân hệ này gọi sang Nhân sự để biết nhân viên còn hiệu lực. Không gọi ngược: Nhân sự không đọc bảng mật khẩu.

<p class="diagram-caption">Hình 2.1 — Ranh giới M01</p>

```mermaid
flowchart LR
  hr[Nhân sự] --> auth[Người dùng và Phân quyền]
  auth -.-> hr
  order[Đơn hàng] --> auth
```

## 3. Quyết định của phân hệ

Cách phân hệ này dùng JWT đã chốt ở nền tảng, và các lựa chọn mà cả Xác thực lẫn Phân quyền cùng dùng.

| ID | Quyết định | Đã chọn | Phương án loại | Vì sao |
|----|------------|---------|----------------|--------|
| M01-jwt-alg | Thuật toán ký | RS256 | HS256 | Khóa công khai cho phân hệ khác kiểm tra chữ ký mà không giữ bí mật ký |
| M01-access-ttl | Thời hạn access token | 15 phút | 8 giờ | Token rò rỉ thì cửa sổ ngắn. Phân quyền đọc cùng thời hạn |
| M01-refresh-ttl | Thời hạn refresh token | 7 ngày | 30 ngày | Đủ một tuần vận hành ca. Xác thực phát, Phân quyền không cấp lại |
| M01-key | Nơi giữ khóa ký | Bộ quản lý bí mật | File trong repo | Cả hai feature đều phụ thuộc một cặp khóa |
| M01-claims | Claim cả hai phía cùng hiểu | `sub`, `roles` | Nhét đủ mã quyền vào token | Phân quyền đối chiếu vai trò. Danh sách quyền chi tiết không phình token |

Băm mật khẩu chỉ Xác thực dùng, nên nằm ở [`features/auth/feature.md`](features/auth/feature.md) mục 5. Thời hạn cache quyết định quyền chỉ Phân quyền dùng, nên nằm ở [`features/permission/feature.md`](features/permission/feature.md) mục 5.

## 4. Dữ liệu logic

<p class="diagram-caption">Hình 4.1 — Thực thể logic</p>

```mermaid
erDiagram
  USER ||--o| CREDENTIAL : has
  USER ||--o{ REFRESH_TOKEN : has
  USER ||--o{ USER_ROLE : has
  ROLE ||--o{ USER_ROLE : grants
  ROLE ||--o{ ROLE_PERMISSION : has
  PERMISSION ||--o{ ROLE_PERMISSION : named
  USER ||--o{ AUDIT_EVENT : emits
```

`AUDIT_EVENT` trên hình là thực thể hoãn. Không kê khai thuộc tính.

| Thực thể | Feature sở hữu | Trạng thái | Ghi chú |
|----------|----------------|------------|---------|
| USER | auth | đang làm | Danh tính đăng nhập |
| CREDENTIAL | auth | đang làm | Mật khẩu đã băm |
| REFRESH_TOKEN | auth | đang làm | Phiên làm mới |
| ROLE | permission | đang làm | Vai trò |
| PERMISSION | permission | đang làm | Quyền |
| USER_ROLE | permission | đang làm | Gán vai trò |
| ROLE_PERMISSION | permission | đang làm | Gán quyền |
| AUDIT_EVENT (hoãn) | audit | hoãn | Chưa có cột, chưa có bảng |

| Bảng | Feature sở hữu | Trạng thái |
|------|----------------|------------|
| users | auth | đang làm |
| credentials | auth | đang làm |
| refresh_tokens | auth | đang làm |
| roles | permission | đang làm |
| permissions | permission | đang làm |
| user_roles | permission | đang làm |
| role_permissions | permission | đang làm |

Không có bảng cho Giám sát.

## 5. Feature

<div class="report-item">

**Xác thực** — cấp danh tính và phiên. Đăng nhập, mật khẩu và phiên nằm trong cùng một file.

[`features/auth/feature.md`](features/auth/feature.md)

</div>

<div class="report-item">

**Phân quyền** — gán vai trò và trả lời một người có được làm một việc hay không.

[`features/permission/feature.md`](features/permission/feature.md)

</div>

| Feature hoãn | id | File |
|--------------|----|------|
| Giám sát | `audit` | không tạo thư mục |
