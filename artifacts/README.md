# Artifacts (repo layout)

Deliverables từ các pipeline agent/skills được ghi **trên disk** dưới `artifacts/`, không chỉ trong chat.

## Quy ước chung

```text
artifacts/<pipeline>/
  job.yaml          # manifest — trạng thái job (SSoT khi resume)
  …                 # file vai trò — tên cố định, xem SSoT từng pipeline
```

| Thành phần | Ý nghĩa |
|------------|---------|
| `<pipeline>` | Loại pipeline (`business-discovery`, …) — **không** đặt `planner` cho phase khảo sát BRD |
| `job.yaml` | Bản ghi `BusinessDiscoveryJob` (hoặc schema tương đương pipeline khác) |
| `job_id` (trong YAML) | Định danh logic trong manifest — **không** tạo thư mục con |

Một repo / workspace: **một job đang chạy** mỗi pipeline folder (job mới → archive hoặc xóa artifact cũ nếu user yêu cầu).

Chat vẫn emit `## BusinessDiscoveryJob` / `## Checkpoint` để đọc nhanh; **resume và automation** đọc `job.yaml` trong `output_dir`.

## Phase: Business discovery

SSoT chi tiết: [`skills/business-discovery-orchestrator/references/pipeline/artifact-layout.md`](../skills/business-discovery-orchestrator/references/pipeline/artifact-layout.md).

```text
artifacts/business-discovery/
  job.yaml
  domain_context.md
  business_overview_draft.md   # ephemeral — xóa sau W (mặc định)
  review_report.md
  business_overview.md
```

Invoke: `@business-discovery-orchestrator` hoặc `@orchestrator` + `Pipeline: BusinessDiscovery`.

## Phase: Technical overview

SSoT chi tiết: [`skills/technical-overview-orchestrator/references/pipeline/artifact-layout.md`](../skills/technical-overview-orchestrator/references/pipeline/artifact-layout.md).

```text
artifacts/technical-overview/
  job.yaml
  technical_overview_draft.md   # ephemeral — xóa sau W (mặc định)
  review_report.md
  decisions.md
  technical_overview.md
```

Một folder phẳng, không có subfolder theo dự án. Nguồn: `artifacts/business-discovery/business_overview.md` khi job discovery đã `completed`.

Invoke: `@technical-overview-orchestrator` hoặc `@orchestrator` + `Pipeline: TechnicalOverview`.

## Phase: Module design

SSoT chi tiết: [`skills/module-design-orchestrator/references/pipeline/artifact-layout.md`](../skills/module-design-orchestrator/references/pipeline/artifact-layout.md).

```text
artifacts/modules/
  index.yaml
  platform_decisions.md
  coding_conventions.md            # quy ước code. Pipeline không đọc, không chấm
  platform_proposal.md             # chỉ khi nền tảng chưa chốt
  M01-auth-rbac/
    job.yaml
    module_overview_draft.md       # ephemeral — xóa sau W (mặc định)
    review_report.md
    security_report.md             # khi feature đụng danh tính hoặc quyền
    module_overview.md
    features/
      auth/                        # thư mục tiếng Anh
        feature_draft.md           # ephemeral — xóa sau W
        feature.md
      permission/                  # chỉ khi in_scope
        feature.md
```

Một job một phân hệ. Nguồn: `artifacts/technical-overview/technical_overview.md` khi job đó đã `completed`. Feature hoãn không có thư mục. Tên thư mục feature là id tiếng Anh (`auth`, `permission`), không phiên âm tên nhóm 4.1. File bên trong thư mục là `feature.md` và `feature_draft.md`.

Bản điền sẵn để nhìn cây thư mục: [`modules/_example/README.md`](modules/_example/README.md). Đó không phải job đang chạy.

Invoke: `@module-design-orchestrator` hoặc `@orchestrator` + `Pipeline: ModuleDesign`.

## Git

Thư mục pipeline có thể có `.gitkeep` và `README.md`; artifact job thường **không commit** (thêm `artifacts/business-discovery/job.yaml` và `artifacts/business-discovery/*.md` vào `.gitignore` project nếu cần — giữ `README.md`, `_example/`).