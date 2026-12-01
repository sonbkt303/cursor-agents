# Role output contracts

Constraints per pipeline role. Artifact names: [`artifact-layout.md`](artifact-layout.md).

## O — Host (`business-discovery-orchestrator` / `orchestrator`)

- **Output dir**: `artifacts/business-discovery/` per [`artifacts/README.md`](../../../../artifacts/README.md)
- **Output file (manifest)**: `job.yaml` — full `BusinessDiscoveryJob` per [`job-schema.md`](job-schema.md)
- **Must**: Create `output_dir` on job start; write then update `job.yaml` on every checkpoint
- **Must**: Pass absolute/relative paths from `job.artifacts.*` to delegated agents
- **Resume**: Read existing `artifacts/business-discovery/job.yaml`; reset artifacts only when user starts a new job
- **Must not**: Store pipeline state only in chat (disk is SSoT for resume)

## R — Research (`domain-research-agent`)

- **Input**: User brief, optional retry feedback / `review_report.md`
- **Output file**: `domain_context.md`
- **Section tree**: **Domain context sections** below. The agent does not keep a second copy
- **Must**: Sources table, questions table, glossary (≥3 terms if specialized industry); job `locale` (default `vi`, headings per `templates/brd-template.md` §B.2)
- **Must not**: Subsystem table, Out of scope / Future phases / Business rules sections, PASS/FAIL

### Domain context sections

`locale: vi` uses the headings below. `locale: en` uses the same order with English headings (Document info, Summary, Industry context, Glossary, Sources, Stakeholders, Signals from the brief, Open questions, Blocking choices, Assumptions, Research gaps, Retry notes). Do not mix languages.

1. Title: Bối cảnh nghiệp vụ
2. Thông tin tài liệu — table columns: Mã công việc, Khách hàng / dự án, Lĩnh vực, Ngôn ngữ, Phiên bản, Nguồn đã xem
3. Tóm tắt — 3–5 sentences: what the customer may need, which industry, what is still unclear
4. Bối cảnh ngành — bullets: Phân khúc, Cơ cấu tổ chức thường gặp, Công cụ phổ biến trong ngành, Quy định hoặc tuân thủ (if any)
5. Thuật ngữ nghiệp vụ — columns: Thuật ngữ, Nghĩa trong lĩnh vực này
6. Tham chiếu — columns: #, Nhận định, Nguồn, Độ tin cậy (Cao / Trung bình / Thấp)
7. Các bên liên quan (nội bộ — không đưa sang tài liệu gửi khách) — columns: Vai trò, Mối quan tâm, Độ tin cậy
8. Tín hiệu từ mô tả bài toán — Khách đã nêu / Chưa rõ
9. Câu hỏi cần làm rõ — columns: Mã, Câu hỏi, Vì sao cần, Người trả lời, Chặn? (CÓ / KHÔNG)
10. Câu chặn — phương án chọn. For each row with Chặn? = CÓ, add one `blocking_question_pack` item the orchestrator maps to AskQuestion (`user-question-pack.md`):

```yaml
blocking_question_pack:
  - id: Q-1
    prompt: "<short question in the job locale>"
    allow_multiple: false
    options:
      - id: q1_option_a
        label: "<option A — concrete>"
      - id: q1_option_b
        label: "<option B>"
      - id: q1_other
        label: "Khác / chưa rõ (mô tả thêm trong chat)"
```

- 2–5 concrete options per blocking question (not only yes/no, unless the choice really is binary)
- Options a customer would recognize (scale, sales channel, current process, legal, …)
- If one option is assumed, label it as an assumption and cite `A-n`

11. Giả định — columns: Mã, Giả định, Rủi ro nếu sai
12. Khoảng trống nghiên cứu — bullets
13. Ghi chú khi làm lại — on retry, what changed from `review_report` or user feedback. Empty on the first write

## B — BA (`ba-agent`)

- **Input**: Brief, full `domain_context.md`, resolved BLOCKING answers
- **Output file**: `business_overview_draft.md`
- **Body**: `templates/brd-template.md` §D (no 1.4, no 2.4), figures §B.1, locale §B.2, no §B.3 sections. Raw markdown. No CSS
- **Must**: Hình 1 and Hình 3 are handoff tables; Hình 2 is one business `mindmap`; each 3.x has a Hôm nay | Khi có hệ thống table and a Việc trên hệ thống table; a Part 3 mind map only with three or more groups; job `locale` per §B.2
- **Must not**: Tech stack, API design, unsourced customer facts, or §B.3 sections (Out of scope, Future phases, Business rules)

### Draft envelope (B)

File order. Writer copies only the body into `business_overview.md`.

1. Title — `vi`: Bản nháp phân tích nghiệp vụ (nội bộ). `en`: Business analysis draft (internal)
2. Draft info table — columns: Mã công việc, Ngôn ngữ, Khuôn (template path), Trạng thái (Nháp để duyệt), Nguồn (`domain_context.md` version)
3. Body — Phần 1–5 from `templates/brd-template.md` §D, without §C CSS and without the styled document chrome Writer adds
4. Ma trận truy vết (nội bộ — không đưa sang bản khách) — columns: Mục tài liệu, Tham chiếu domain_context, Ghi chú
5. Ghi chú khi làm lại — what changed versus the previous draft. Empty on the first write

## V — Review (`review-agent`)

- **Input**: `domain_context.md` + `business_overview_draft.md` + job `quality_gate`
- **Output file**: `review_report.md`
- **Must**: Rubric table per [`rubric.md`](rubric.md), retry routing
- **Artifact type**: `Business Discovery`

## W — Writer (`writer-agent`)

- **Input**: Approved `business_overview_draft.md`, `templates/brd-template.md`, job meta
- **Output file**: `business_overview.md` (fixed name)
- **Must**: Fill §D with §C CSS, §B.1 business pictures, §B.2 locale (default `vi`), §B.3 forbidden sections
- **Must**: Hình 1 and Hình 3 are handoff tables; Hình 2 is one `mindmap`; each subsystem has a Hôm nay | Khi có hệ thống table and a Việc trên hệ thống table; checklist §E. No flowchart or technical foundation tier
- **Must**: Preserve tone; missing numbers use the §B.2 token
- **Gate**: `user_gate.approved_for_writer: true` and review PASS or PASS_WITH_NOTES
- **After write**: delete `business_overview_draft.md` unless user `Keep draft after final`; on **Revise BA**, B recreates draft

## User gates (not a role)

Host uses **`AskQuestion`** per [`user-question-pack.md`](user-question-pack.md).

1. **After R**: BLOCKING form before B
2. **After V**: Approve / revise / abort before W