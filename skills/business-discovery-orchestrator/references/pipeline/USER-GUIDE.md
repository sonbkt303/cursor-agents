# Hướng dẫn: business-discovery-orchestrator

## Khi nào dùng

Brief phần mềm mơ hồ → phân tích nghiệp vụ → review → **business overview** gửi khách.

## Template & artifact

- Brief + style: [`templates/brd-template.md`](../../../../templates/brd-template.md) (§A, **§B.1**, §B.2 ngôn ngữ, §B.3 mục cấm, §D)
- Cấu trúc bản giao: [`BRD_Template_PhanTichNghiepVu.md`](../../../../BRD_Template_PhanTichNghiepVu.md)
- Ngôn ngữ mặc định **tiếng Việt** (`locale: vi`). Bản tiếng Anh: `Locale: en`. Tiếng Việt là văn phong tài liệu nghiệp vụ, không trộn câu Anh–Việt; từ chuyên môn giữ nguyên và giải thích ở mục thuật ngữ.
- Không có mục **Ngoài phạm vi**, **Giai đoạn sau**, **Quy tắc nghiệp vụ**.
- Tên file cố định: [`artifact-layout.md`](artifact-layout.md)

## Cách gọi

```text
@business-discovery-orchestrator
Use business-discovery-orchestrator.
```

Copy **§A** từ `templates/brd-template.md`. Hoặc `@orchestrator` + `Pipeline: BusinessDiscovery`.

## Draft vs final

- **`business_overview_draft.md`**: chỉ lúc đang phân tích / chờ review / trước khi viết final — để rubric và Writer làm việc, không gửi khách.
- **`business_overview.md` (gửi khách)**: mind map các mảng việc, bảng ai đang làm gì, bảng một việc đi từ đầu đến báo cáo, và với mỗi mảng một bảng Hôm nay / Khi có hệ thống. Thuần nghiệp vụ — xem template **§B.1**.
- Sau khi có **`business_overview.md`**: skill **xóa draft** (mặc định). Muốn giữ: nói `Keep draft after final`.
- Đánh giá lại: `Revise BA` → tạo lại draft → V → W.

Chi tiết: [`artifact-layout.md`](artifact-layout.md).

## Output (mỗi job)

Layout repo: [`artifacts/README.md`](../../../../artifacts/README.md).

```
artifacts/business-discovery/
  job.yaml
  domain_context.md
  business_overview_draft.md
  review_report.md
  business_overview.md
```

**`job.yaml`** = manifest (`BusinessDiscoveryJob`) — cập nhật sau mỗi checkpoint; dùng để **resume** (`Output dir: artifacts/business-discovery`).

## Resume job

```text
@business-discovery-orchestrator
Use business-discovery-orchestrator.
Output dir: artifacts/business-discovery
Resume from job.yaml.
```

## Luồng & form

AskQuestion — [`user-question-pack.md`](user-question-pack.md).

## Roles

| Role | Output |
|------|--------|
| R | `domain_context.md` |
| B | `business_overview_draft.md` |
| V | `review_report.md` |
| W | `business_overview.md` |

## Setup

`scripts/setup.ps1` hoặc `setup.sh`.

## Bước sau

Khi `business_overview.md` đã `completed`, bước tiếp theo là `@technical-overview-orchestrator` (tổng quan kỹ thuật: mã phân hệ, phụ thuộc, sơ đồ nhóm chức năng). Hướng dẫn: [`skills/technical-overview-orchestrator/references/pipeline/USER-GUIDE.md`](../../../technical-overview-orchestrator/references/pipeline/USER-GUIDE.md).
