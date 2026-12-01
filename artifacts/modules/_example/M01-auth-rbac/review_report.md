# Review — M01 Người dùng và Phân quyền

Lần chấm gần nhất. Chấm draft, không chấm bản đã gắn CSS.

**Artifact type:** Module Design
**Verdict:** PASS_WITH_NOTES
**Module score:** 90

### Rubric scores — module overview

| Dimension | Score (0–max) | Max | Notes |
|-----------|---------------|-----|-------|
| D1 Traceability | 23 | 25 | Đủ ba nhóm 4.1. `audit` hoãn, không có thư mục |
| D2 Platform fit | 18 | 20 | JWT lấy từ P-auth. Tham số ký nằm ở mục 3 |
| D3 Data ownership | 23 | 25 | `AUDIT_EVENT` không có cột. Mỗi bảng một chủ |
| D4 Scope | 14 | 15 | Láng giềng đúng mục 4 |
| D5 Template readiness | 14 | 15 | Đủ mục 1–5 |
| **Overall** | **92** | **100** | |

### Rubric scores — auth

| Dimension | Score (0–max) | Max | Notes |
|-----------|---------------|-----|-------|
| D1 Traceability | 18 | 20 | Đúng `features/auth/feature_draft.md` |
| D2 Stack | 18 | 20 | Argon2id chỉ ở feature này |
| D3 Physical data | 23 | 25 | Khóa ngoại ngược được khai bên permission |
| D4 Behavior | 18 | 20 | Có ranh giới tin cậy |
| D5 Template readiness | 14 | 15 | Đủ mục 1–6 |
| **Overall** | **91** | **100** | |

### Rubric scores — permission

| Dimension | Score (0–max) | Max | Notes |
|-----------|---------------|-----|-------|
| D1 Traceability | 18 | 20 | Đúng `features/permission/feature_draft.md` |
| D2 Stack | 17 | 20 | Không chọn lại claim |
| D3 Physical data | 22 | 25 | `user_roles.user_id` trỏ `users` |
| D4 Behavior | 17 | 20 | Từ chối khi hết hạn, không cấp token |
| D5 Template readiness | 14 | 15 | Đủ mục 1–6 |
| **Overall** | **88** | **100** | |

## Module gate

PASS_WITH_NOTES. Không có Critical. Một gợi ý: khi mở lại Giám sát, thêm bảng vào mục lục overview trước khi tạo `features/audit/feature.md`.

Writer được phép sau khi user chốt và security không FAIL.
