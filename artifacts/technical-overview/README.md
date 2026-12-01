# artifacts/technical-overview

Một job = **file cố định** trực tiếp trong thư mục này (không có subfolder theo `job_id` hay tên dự án).

Schema và vòng đời file: [`skills/technical-overview-orchestrator/references/pipeline/artifact-layout.md`](../../skills/technical-overview-orchestrator/references/pipeline/artifact-layout.md).

Manifest: **`job.yaml`** — đồng bộ sau mỗi checkpoint (xem [`job-schema.md`](../../skills/technical-overview-orchestrator/references/pipeline/job-schema.md)).

Ví dụ schema: [`_example/job.yaml`](./_example/job.yaml) (không chạy pipeline trên thư mục `_example`).

Nguồn nghiệp vụ: `artifacts/business-discovery/business_overview.md` (job discovery đã `completed`).
