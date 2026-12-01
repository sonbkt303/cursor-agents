# Role output contracts

Constraints per pipeline role. Artifact names: [`artifact-layout.md`](artifact-layout.md).

## O — Host (`business-discovery-orchestrator` / `orchestrator`)

- **Output dir**: `artifacts/01-business-discovery/` per [`artifacts/README.md`](../../../../artifacts/README.md)
- **Output file (manifest)**: `job.yaml` — full `BusinessDiscoveryJob` per [`job-schema.md`](job-schema.md)
- **Must**: Create `output_dir` on job start; write then update `job.yaml` on every checkpoint
- **Must**: Pass absolute/relative paths from `job.artifacts.*` to delegated agents
- **Resume**: Read existing `artifacts/01-business-discovery/job.yaml`; reset artifacts only when user starts a new job
- **Must not**: Store pipeline state only in chat (disk is SSoT for resume)

## R — Research (`domain-research-agent`)

- **Input**: User brief, optional retry feedback / `review_report.md`
- **Output file**: `domain_context.md`
- **Section tree**: **Domain context sections** below. The agent does not keep a second copy
- **Must**: Sources table, questions table, glossary (≥3 terms if specialized industry); job `locale` (default `vi`, headings per `templates/brd-template.md` §B.2)
- **Must not**: Subsystem table, Out of scope / Future phases / Business rules sections, PASS/FAIL

### Domain context sections

`locale: vi` uses the headings below. `locale: en` uses the same order with English headings (Document info, Summary, Industry context, Glossary, Sources, Stakeholders, Signals from the brief, Open questions, Blocking choices, Assumptions, Research gaps, Retry notes). Do not mix languages.

1. Title. When `locale` is `vi`: Bối cảnh nghiệp vụ. When `locale` is `en`: Domain context
2. Document info. When `locale` is `vi` the heading is Thông tin tài liệu and the columns are Mã công việc, Khách hàng / dự án, Lĩnh vực, Ngôn ngữ, Phiên bản, Nguồn đã xem. English columns: Job id, Customer / project, Industry, Locale, Version, Sources read
3. Summary — 3–5 sentences: what the customer may need, which industry, what is still unclear. When `locale` is `vi` the heading is Tóm tắt
4. Industry context. When `locale` is `vi` the heading is Bối cảnh ngành and the bullets are Phân khúc, Cơ cấu tổ chức thường gặp, Công cụ phổ biến trong ngành, Quy định hoặc tuân thủ (if any). English bullets: Segment, Typical org shape, Common tools in the industry, Regulation or compliance (if any)
5. Glossary. When `locale` is `vi` the heading is Thuật ngữ nghiệp vụ and the columns are Thuật ngữ, Nghĩa trong lĩnh vực này. English columns: Term, Meaning in this domain
6. Sources. When `locale` is `vi` the heading is Tham chiếu and the columns are #, Nhận định, Nguồn, Độ tin cậy (Cao / Trung bình / Thấp). English columns: #, Claim, Source, Confidence (High / Medium / Low)
7. Các bên liên quan (internal — do not copy into the customer document) — columns when `locale` is `vi`: Vai trò, Mối quan tâm, Độ tin cậy. English: Role, Concern, Confidence
8. Tín hiệu từ mô tả bài toán — stated by the customer / still unclear (`Khách đã nêu` / `Chưa rõ` when `locale` is `vi`)
9. Câu hỏi cần làm rõ — columns when `locale` is `vi`: Mã, Câu hỏi, Vì sao cần, Người trả lời, Chặn? (CÓ / KHÔNG). English: ID, Question, Why it is needed, Who answers, Blocking? (YES / NO)
10. Blocking choices. For each row with Blocking? = YES (`Chặn?` = CÓ when `locale` is `vi`), add one `blocking_question_pack` item the orchestrator maps to AskQuestion (`user-question-pack.md`):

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
        label: "Other / not sure yet (add a note in chat)"
```

- 2–5 concrete options per blocking question (not only yes/no, unless the choice really is binary)
- Options a customer would recognize (scale, sales channel, current process, legal, …)
- If one option is assumed, label it as an assumption and cite `A-n`

11. Assumptions. When `locale` is `vi` the heading is Giả định and the columns are Mã, Giả định, Rủi ro nếu sai. English columns: ID, Assumption, Risk if wrong
12. Research gaps — bullets. When `locale` is `vi` the heading is Khoảng trống nghiên cứu
13. Retry notes — on retry, what changed from `review_report` or user feedback. When `locale` is `vi` the heading is Ghi chú khi làm lại. Empty on the first write

## B — BA (`ba-agent`)

- **Input**: Brief, full `domain_context.md`, resolved BLOCKING answers
- **Output file**: `business_overview_draft.md`
- **Body**: `templates/brd-template.md` §D (no 1.4, no 2.4), figures §B.1, locale §B.2, no §B.3 sections. Raw markdown. No CSS
- **Must**: Hình 1 and Hình 3 are handoff tables; Hình 2 is one business `mindmap`; each 3.x has a Hôm nay | Khi có hệ thống table and a Việc trên hệ thống table; a Part 3 mind map only with three or more groups; job `locale` per §B.2
- **Must not**: Tech stack, API design, unsourced customer facts, or §B.3 sections (Out of scope, Future phases, Business rules)

### Draft envelope (B)

File order. Writer copies only the body into `business_overview.md`.

1. Title — `vi`: Bản nháp phân tích nghiệp vụ (nội bộ). `en`: Business analysis draft (internal)
2. Draft info table — columns: Job id, Locale, Template path, Status (Draft for review), Source (`domain_context.md` version). When `locale` is `vi`: Mã công việc, Ngôn ngữ, Khuôn, Trạng thái (Nháp để duyệt), Nguồn
3. Body — Parts 1–5 from `templates/brd-template.md` §D (`Phần 1–5` when `locale` is `vi`), without §C CSS and without the styled document chrome Writer adds
4. Traceability matrix (internal — do not copy into the customer document). When `locale` is `vi` the heading is Ma trận truy vết and the columns are Mục tài liệu, Tham chiếu domain_context, Ghi chú. English columns: Document section, domain_context reference, Note
5. Retry notes — what changed versus the previous draft. When `locale` is `vi` the heading is Ghi chú khi làm lại. Empty on the first write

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