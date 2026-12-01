# artifacts/modules

Một job = **một phân hệ** trong thư mục `Mxx-slug`. Index và quyết định nền tảng dùng chung.

Mỗi feature đang làm là một thư mục tiếng Anh: `features/auth/feature.md`, bản nháp `features/auth/feature_draft.md`. Feature hoãn không có thư mục. `coding_conventions.md` là quy ước code của cả dự án. Pipeline thiết kế phân hệ không đọc và không chấm file đó.

Schema và vòng đời file: [`skills/module-design-orchestrator/references/pipeline/artifact-layout.md`](../../skills/module-design-orchestrator/references/pipeline/artifact-layout.md).

Manifest của phân hệ: **`job.yaml`** — đồng bộ sau mỗi checkpoint (xem [`job-schema.md`](../../skills/module-design-orchestrator/references/pipeline/job-schema.md)).

Cây đã điền mẫu: [`_example/README.md`](./_example/README.md). Schema job nằm ở [`_example/M01-auth-rbac/job.yaml`](./_example/M01-auth-rbac/job.yaml), index ở [`_example/index.yaml`](./_example/index.yaml). Không chạy pipeline trên thư mục `_example`.

Nguồn: `artifacts/technical-overview/technical_overview.md` khi job technical overview đã `completed`.
