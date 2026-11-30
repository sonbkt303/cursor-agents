# Hướng dẫn: business-discovery-orchestrator

## Khi nào dùng

Brief phần mềm mơ hồ → phân tích nghiệp vụ → review → **business overview** gửi khách.

## Template & artifact

- Brief + style: [`templates/brd-template.md`](../../../../templates/brd-template.md) (§A prompt, **§B.1 visual-first**, §D output)
- Tên file cố định: [`artifact-layout.md`](artifact-layout.md)

## Cách gọi

```text
@business-discovery-orchestrator
Use business-discovery-orchestrator.
```

Copy **§A** từ `templates/brd-template.md`. Hoặc `@orchestrator` + `Pipeline: BusinessDiscovery`.

## Draft vs final

- **`business_overview_draft.md`**: chỉ lúc đang phân tích / chờ review / trước khi viết final — để rubric và Writer làm việc, không gửi khách.
- **`business_overview.md` (gửi khách)**: ưu tiên **sơ đồ Mermaid + bảng**, văn bản ngắn — xem template **§B.1**.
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