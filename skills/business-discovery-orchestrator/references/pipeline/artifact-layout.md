# Artifact layout (SSoT) — Business discovery phase

Repo root layout: [`artifacts/README.md`](../../../../artifacts/README.md).

Thư mục pipeline **`business-discovery`** và **tên file cố định** — không thêm subfolder theo dự án hay `job_id`.

Định danh dự án: `project_name`, `customer_name`, `job_id` **chỉ trong** `job.yaml` (manifest).

## Cây chuẩn

```text
artifacts/business-discovery/
  job.yaml                    # manifest — BusinessDiscoveryJob (SSoT on disk)
  domain_context.md           # R — research (giữ lại)
  business_overview_draft.md  # B — chỉ khi đang draft / revise
  review_report.md            # V — giữ lại (lịch sử chấm điểm)
  business_overview.md        # W — bản khách (styled)
```

Ba file `domain_context.md`, `business_overview_draft.md`, `business_overview.md` viết theo `job.locale` (mặc định `vi`). Bản nháp và bản khách theo `BRD_Template_PhanTichNghiepVu.md`. Không có mục Ngoài phạm vi, Giai đoạn sau, Quy tắc nghiệp vụ.

## Manifest `job.yaml`

| | |
|---|---|
| **Nội dung** | Cùng schema với khối chat `## BusinessDiscoveryJob` ([`job-schema.md`](job-schema.md)) |
| **Khi tạo** | Ngay sau intake — `output_dir` = `artifacts/business-discovery`, ghi `job.yaml` **trước** role R |
| **Cập nhật** | Sau **mỗi** checkpoint: `status`, `blocking_questions`, `review`, `user_gate`, `retry`, `interactive` |
| **Resume** | Đọc `artifacts/business-discovery/job.yaml` + artifact có sẵn; emit checkpoint ngắn, không đoán state từ chat cũ |
| **Chat vs disk** | Transcript = log; **`job.yaml` + artifact paths = source of truth** khi tiếp tục session |
| **Job mới** | Khác `project_name` / brief mới — xác nhận với user (archive hoặc ghi đè artifact trong cùng folder) |

Checkpoint **bắt buộc** ghi dòng disk khi đã sync:

`Updated: artifacts/business-discovery/job.yaml`

## Path trong job

Trong `artifacts:` của job (và `job.yaml`):

```yaml
artifacts:
  job: "artifacts/business-discovery/job.yaml"
  domain_context: "artifacts/business-discovery/domain_context.md"
  business_overview_draft: "artifacts/business-discovery/business_overview_draft.md"
  review_report: "artifacts/business-discovery/review_report.md"
  business_overview: "artifacts/business-discovery/business_overview.md"
```

`output_dir` luôn = `artifacts/business-discovery`.

## Tại sao có draft?

| Giai đoạn | Draft cần vì |
|-----------|----------------|
| **B → V** | `review-agent` chấm **domain_context + draft** (rubric), không chấm file HTML/CSS nặng |
| **V → W** | Writer copy nội dung draft, thêm style — draft dễ diff, không lẫn markup |
| **Revise BA** | Sửa draft, chạy lại V; final cũ có thể lỗi thời |

**Final** (`business_overview.md`) = deliverable khách; **draft** = working copy nội bộ trong pipeline.

Draft **không** thay thế `domain_context` (research) hay `review_report` (điểm/feedback).

## Vòng đời draft (mặc định)

```text
[Chưa có draft] → B tạo business_overview_draft.md
  → V, W
  → status: completed + business_overview.md giao xong
  → XÓA business_overview_draft.md (khuyến nghị) trừ khi user giữ để đối chiếu
```

| Sự kiện | Draft |
|---------|--------|
| User **Revise research** | Giữ hoặc xóa draft (invalid) — B tạo lại sau R |
| User **Revise BA** | Ghi đè / tạo lại `business_overview_draft.md` |
| Job **completed** | **Xóa** `business_overview_draft.md` nếu `business_overview.md` đã tồn tại và user không yêu cầu giữ |
| Muốn **đánh giá lại** (V) | B (hoặc skill) **tạo lại** draft từ `domain_context` + brief |

Orchestrator / skill: sau bước W thành công, ghi trong checkpoint:

`Removed: business_overview_draft.md (completed; regenerate on Revise BA).`

Giữ draft chỉ khi user nói rõ: `Keep draft after final` hoặc job `status` chưa `completed`.

## File luôn giữ trong job folder (khi đã tạo)

- `job.yaml` — manifest (luôn giữ, kể cả `completed` / `aborted`)
- `domain_context.md` — nguồn research, retry R
- `review_report.md` — trace review lần cuối
- `business_overview.md` — bản chính thức (sau W)

## Legacy

`artifacts/brd/`, `brd_draft.md`, `BRD_*.md`, subfolder `artifacts/business-discovery/<job_id>/` — không dùng job mới.