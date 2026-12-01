# Artifact layout (SSoT) — Technical overview phase

Repo root layout: [`artifacts/README.md`](../../../../artifacts/README.md).

Thư mục pipeline **`technical-overview`** và **tên file cố định**. Không thêm subfolder theo dự án hay `job_id`.

Định danh dự án: `project_name`, `customer_name`, `job_id` **chỉ trong** `job.yaml`.

## Cây chuẩn

```text
artifacts/technical-overview/
  job.yaml                      # manifest — TechnicalOverviewJob
  technical_overview_draft.md   # P — chỉ khi đang draft / revise
  review_report.md              # V — lần chấm gần nhất
  decisions.md                  # quyết định đã chốt (giữ qua các lần cập nhật)
  technical_overview.md         # W — bản giao
```

Nguồn nghiệp vụ nằm ngoài folder này: `artifacts/business-discovery/business_overview.md`.

## Manifest `job.yaml`

| | |
|---|---|
| **Nội dung** | Cùng schema với khối chat `## TechnicalOverviewJob` ([`job-schema.md`](job-schema.md)) |
| **Khi tạo** | Sau precondition — ghi `job.yaml` **trước** role P |
| **Cập nhật** | Sau **mỗi** checkpoint |
| **Resume** | Đọc `job.yaml` + hash mới của business overview |
| **Job mới** | Khác `project_name` — hỏi archive hoặc ghi đè. Archive là việc người dùng copy folder ra ngoài. Skill không tạo `artifacts/technical-overview/<slug>/` |

Checkpoint ghi dòng disk khi đã sync:

`Updated: artifacts/technical-overview/job.yaml`

## Path trong job

```yaml
artifacts:
  job: "artifacts/technical-overview/job.yaml"
  technical_overview_draft: "artifacts/technical-overview/technical_overview_draft.md"
  review_report: "artifacts/technical-overview/review_report.md"
  decisions: "artifacts/technical-overview/decisions.md"
  technical_overview: "artifacts/technical-overview/technical_overview.md"
```

`output_dir` luôn = `artifacts/technical-overview`.

## Vì sao có draft?

| Giai đoạn | Draft cần vì |
|-----------|----------------|
| **P → V** | Review chấm markdown + mermaid, không chấm file đã gắn CSS |
| **V → W** | Writer gắn style từ template; draft dễ đối chiếu |
| **Góp ý** | Sửa draft, chạy lại V |

Draft không thay `decisions.md` hay `review_report.md`.

## Vòng đời draft

```text
[Chưa có draft] → P tạo technical_overview_draft.md
  → V, user chốt, W
  → status: completed + technical_overview.md
  → XÓA technical_overview_draft.md trừ khi user giữ
```

| Sự kiện | Draft |
|---------|--------|
| Business overview đổi hash | Giữ phần phân hệ không đổi; viết lại phân hệ trong `stale.changed_sections` |
| User góp ý | Ghi đè draft, V chạy lại |
| Job **completed** | **Xóa** draft nếu bản giao đã có và user không nói `Keep draft after final` |

Sau W thành công, checkpoint ghi:

`Removed: technical_overview_draft.md (completed; regenerate on revise or stale).`

## File luôn giữ

- `job.yaml`
- `decisions.md`
- `review_report.md` — lần review cuối
- `technical_overview.md` — sau W

## Đọc file, không dán bản style

Host đưa **đường dẫn** cho P, V, W. Không dán nguyên `technical_overview.md` đã gắn CSS vào prompt.
