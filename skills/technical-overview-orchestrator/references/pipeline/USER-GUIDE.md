# Hướng dẫn: technical-overview-orchestrator

## Khi nào dùng

Đã có `business_overview.md` (job business discovery `completed`) và cần bản tổng quan kỹ thuật: mã phân hệ, phụ thuộc một chiều, sơ đồ nhóm chức năng từng phân hệ.

Chưa có business overview thì chạy `@business-discovery-orchestrator` trước.

## Template và artifact

- Khung bản giao: [`templates/technical-overview-template.md`](../../../../templates/technical-overview-template.md)
- CSS chính: [`templates/document-style.md`](../../../../templates/document-style.md) §3, cộng §C của template technical overview
- Ngôn ngữ lấy từ job discovery (`locale`, mặc định tiếng Việt)
- Tên file cố định, không có thư mục con theo dự án: [`artifact-layout.md`](artifact-layout.md)
- Ví dụ đã điền (Balitex, không copy danh mục phân hệ sang dự án khác): [`example/technical-overview.md`](../../../../example/technical-overview.md)

## Cách gọi

```text
@technical-overview-orchestrator
Use technical-overview-orchestrator.
Execution mode: interactive
Source: artifacts/business-discovery/business_overview.md
Output dir: artifacts/technical-overview
```

Có repo để viết mục 6 (prototype, route, model): thêm `Repo: <đường dẫn>`. Không có dòng `Repo` thì bản giao không có mục 6.

Hoặc `@orchestrator` + `Pipeline: TechnicalOverview`.

## Draft và bản giao

- **`technical_overview_draft.md`**: markdown + mermaid để review. Không gửi đi.
- **`technical_overview.md`**: bản đã gắn style, sau khi review đạt và bạn chốt.
- Sau khi ghi bản giao, skill **xóa draft** trừ khi bạn nói `Keep draft after final`.
- **`decisions.md`**: mã phân hệ, cạnh phụ thuộc, phương án đã loại. Giữ khi business overview đổi.

## Output

```text
artifacts/technical-overview/
  job.yaml
  technical_overview_draft.md
  review_report.md
  decisions.md
  technical_overview.md
```

## Resume

```text
@technical-overview-orchestrator
Use technical-overview-orchestrator.
Output dir: artifacts/technical-overview
Resume from job.yaml.
```

Skill tính lại SHA-256 của business overview. Hash đổi thì chỉ viết lại phân hệ có mục 2.2 / 3.x thay đổi, rồi chấm lại cả draft.

## Luồng

AskQuestion — [`user-question-pack.md`](user-question-pack.md).

1. Hỏi giả định (nhà máy, đăng nhập, cấp duyệt, phạm vi dữ liệu) nếu chưa trả lời.
2. Agent P viết draft.
3. Agent V chấm. Dưới 75 hoặc một chiều dưới 60: P sửa, tối đa 2 lần FAIL liên tiếp.
4. Đạt ngưỡng: bạn chốt, góp ý, hoặc dừng.
5. Góp ý thì P sửa và V chấm lại trước khi bạn xem tiếp.
6. Góp ý làm đổi danh sách phân hệ thì dừng và quay về business discovery.
7. Bạn chốt thì Writer ghi `technical_overview.md`.

## Roles

| Role | Output |
|------|--------|
| P | `technical_overview_draft.md` |
| V | `review_report.md` |
| W | `technical_overview.md` |

## Setup

`scripts/setup.ps1` hoặc `setup.sh` (cần chạy lại một lần để symlink skill mới).
