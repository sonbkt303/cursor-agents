# Artifacts (repo layout)

Deliverables từ các pipeline agent/skills được ghi **trên disk** dưới `artifacts/`, không chỉ trong chat.

## Quy ước chung

```text
artifacts/<pipeline>/<job_id>/
  job.yaml          # manifest — trạng thái job (SSoT khi resume)
  …                 # file vai trò — tên cố định, xem SSoT từng pipeline
```

| Thành phần | Ý nghĩa |
|------------|---------|
| `<pipeline>` | Loại pipeline (`business-discovery`, …) — **không** đặt `planner` cho phase khảo sát BRD |
| `<job_id>` | Kebab-case hoặc UUID — **một thư mục = một job** |
| `job.yaml` | Bản ghi `BusinessDiscoveryJob` (hoặc schema tương đương pipeline khác) |

Chat vẫn emit `## BusinessDiscoveryJob` / `## Checkpoint` để đọc nhanh; **resume và automation** đọc `job.yaml` trong `output_dir`.

## Phase: Business discovery

SSoT chi tiết: [`skills/business-discovery-orchestrator/references/pipeline/artifact-layout.md`](../skills/business-discovery-orchestrator/references/pipeline/artifact-layout.md).

```text
artifacts/business-discovery/<job_id>/
  job.yaml
  domain_context.md
  business_overview_draft.md   # ephemeral — xóa sau W (mặc định)
  review_report.md
  business_overview.md
```

Invoke: `@business-discovery-orchestrator` hoặc `@orchestrator` + `Pipeline: BusinessDiscovery`.

## Git

Thư mục pipeline có thể có `.gitkeep`; nội dung job thường **không commit** (thêm `artifacts/business-discovery/*/` vào `.gitignore` project nếu cần).