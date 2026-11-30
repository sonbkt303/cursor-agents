# artifacts/business-discovery

Một job = **file cố định** trực tiếp trong thư mục này (không có subfolder theo `job_id`).

Schema & vòng đời file: [`skills/business-discovery-orchestrator/references/pipeline/artifact-layout.md`](../../skills/business-discovery-orchestrator/references/pipeline/artifact-layout.md).

Manifest: **`job.yaml`** — đồng bộ sau mỗi checkpoint (xem [`job-schema.md`](../../skills/business-discovery-orchestrator/references/pipeline/job-schema.md)).

Ví dụ schema: [`_example/job.yaml`](./_example/job.yaml) (không chạy pipeline trên thư mục `_example`).