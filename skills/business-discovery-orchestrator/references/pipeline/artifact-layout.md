# Artifact layout (SSoT) — Business discovery phase

Repo root layout: [`artifacts/README.md`](../../../../artifacts/README.md).

Thư mục và **tên file cố định** — không dùng slug trong tên file (chỉ `<job_id>` ở cấp thư mục).

## Cây chuẩn

```text
artifacts/business-discovery/<job_id>/
  job.yaml                    # manifest — BusinessDiscoveryJob (SSoT on disk)
  domain_context.md           # R — research (giữ lại)
  business_overview_draft.md  # B — chỉ khi đang draft / revise
  review_report.md            # V — giữ lại (lịch sử chấm điểm)
  business_overview.md        # W — bản khách (styled)
```

## Manifest `job.yaml`

| | |
|---|---|
| **Nội dung** | Cùng schema với khối chat `## BusinessDiscoveryJob` ([`job-schema.md`](job-schema.md)) |
| **Khi tạo** | Ngay sau intake — tạo `output_dir`, ghi `job.yaml` **trước** role R |
| **Cập nhật** | Sau **mỗi** checkpoint: `status`, `blocking_questions`, `review`, `user_gate`, `retry`, `interactive` |
| **Resume** | User mở lại job: đọc `artifacts/business-discovery/<job_id>/job.yaml` + artifact có sẵn; emit checkpoint ngắn, không đoán state từ chat cũ |
| **Chat vs disk** | Transcript = log; **`job.yaml` + artifact paths = source of truth** khi tiếp tục session |

Checkpoint **bắt buộc** ghi dòng disk khi đã sync:

`Updated: artifacts/business-discovery/<job_id>/job.yaml`

## Path trong job

Trong `artifacts:` của job (và `job.yaml`):

```yaml
artifacts:
  job: "artifacts/business-discovery/<job_id>/job.yaml"
  domain_context: "artifacts/business-discovery/<job_id>/domain_context.md"
  business_overview_draft: "artifacts/business-discovery/<job_id>/business_overview_draft.md"
  review_report: "artifacts/business-discovery/<job_id>/review_report.md"
  business_overview: "artifacts/business-discovery/<job_id>/business_overview.md"
```

`output_dir` luôn = `artifacts/business-discovery/<job_id>`.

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

`artifacts/brd/`, `brd_draft.md`, `BRD_*.md` — không dùng job mới.