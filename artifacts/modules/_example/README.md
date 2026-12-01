# Ví dụ output — thiết kế phân hệ

Bản minh họa để nhìn cây thư mục. Không phải job đang chạy. Không chạy pipeline trên `_example`.

Bản giao thật nằm ở `artifacts/modules/`, không nằm trong thư mục này. `coding_conventions.md` ở đây là bản điền mẫu. File trống để người implement điền là `artifacts/modules/coding_conventions.md`.

## Cây

```text
artifacts/modules/_example/
  index.yaml
  platform_decisions.md          # giữ — hợp đồng cả dự án
  coding_conventions.md          # giữ — pipeline không đọc
  platform_proposal.md           # tạm — xóa sau khi user chấp nhận bốn dòng
  M01-auth-rbac/
    job.yaml
    module_overview.md           # giữ — công nghệ của phân hệ
    module_overview_draft.md     # tạm — xóa sau Writer
    review_report.md             # giữ — lần chấm cuối
    security_report.md           # giữ — vì feature đụng danh tính hoặc quyền
    upstream_change_request.md   # chỉ khi feedback đòi sửa nguồn
    features/
      auth/
        feature.md               # giữ
        feature_draft.md         # tạm — xóa sau Writer
      permission/
        feature.md               # giữ
        feature_draft.md         # tạm — xóa sau Writer
```

`audit` (Giám sát) là feature hoãn trên job. Không có thư mục `features/audit/`.

## Đọc theo tầng quyết định

| Câu hỏi | File |
|---------|------|
| Runtime, database, kiểu API, cơ chế xác thực, id, giờ, lỗi, phân trang | `platform_decisions.md` |
| Tham số JWT và claim dùng chung cho Xác thực lẫn Phân quyền | `M01-auth-rbac/module_overview.md` mục 3 |
| Khóa mật khẩu, khóa phiên, thời hạn cache quyền | `features/auth/feature.md` hoặc `features/permission/feature.md` mục 5 |
| Cách đặt tên file mã nguồn, lint, log | `coding_conventions.md` |
