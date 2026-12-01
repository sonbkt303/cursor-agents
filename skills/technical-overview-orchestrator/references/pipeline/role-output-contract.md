# Role output contracts

Constraints per pipeline role. Artifact names: [`artifact-layout.md`](artifact-layout.md).

## O — Host (`technical-overview-orchestrator` / `orchestrator`)

- **Output dir**: `artifacts/technical-overview/` per [`artifacts/README.md`](../../../../artifacts/README.md)
- **Output file (manifest)**: `job.yaml` — full `TechnicalOverviewJob` per [`job-schema.md`](job-schema.md)
- **Must**: Check preconditions in `SKILL.md` before P. Hash the business overview. Write then update `job.yaml` on every checkpoint
- **Must**: Pass paths, the source hash, and `decisions.md` to delegated agents. Do not paste the styled overview
- **Must**: AskQuestion at `user_blocking` and `user_review` per [`user-question-pack.md`](user-question-pack.md)
- **Must not**: Call `architecture-agent` or `adversarial-critic`. Create a project subfolder. Let P change a subsystem list
- **Resume**: Read `job.yaml`. Re-hash. Set `stale` when the hash differs

## P — Decomposition (`solution-decomposition-agent`)

- **Input**: `business_overview.md` (mục 2.2, 3.x), discovery `job.yaml` locale, `decisions.md`, resolved BLOCKING answers, optional `source.repo_path`, on retry the Re-review Criteria verbatim
- **Output file**: `technical_overview_draft.md`
- **Body**: `templates/technical-overview-template.md` §B and §D as raw markdown. No CSS, no report-meta HTML. Diagrams per §B.3. Locale per §B.4
- **Envelope**: **Draft envelope (P)** below. The agent does not keep a second copy
- **Must**: Mục 1, 2, 3, 4, 4.1. One module per 2.2 row. Stable `Mxx` from `decisions.md` or, on first run, in 2.2 order starting at M01. Flowchart per module. Locale of the job
- **Must**: Mark industry knowledge and any technology as chưa chốt. Append new decisions only when the user confirmed them or this is the first code assignment
- **Must**: On retry, a disposition row for every finding: chấp nhận, đổi cách viết, or bác with a source citation. A Critical finding cannot disappear
- **Must not**: Add or drop a subsystem. Copy business-overview paragraphs. State a stack as chosen. Write mục 6 without a repo. Renumber modules. Contradict `decisions.md`. Use a mind map as the module diagram

### Draft envelope (P)

File order. Writer copies only the body into `technical_overview.md` and drops the items in template §B.5.

1. Title — `vi`: Bản nháp tổng quan kỹ thuật (nội bộ). `en`: Technical overview draft (internal)
2. Draft info table — columns: Project, Locale, Source hash, Stale sections, Repo
3. Source conflict — `vi` heading Mâu thuẫn nguồn, `en` Source conflict. Body is `None`, or a stop line: feedback conflicts with the business overview at `<section>`, and no module edits follow
4. Assumptions table — columns: ID, Nội dung, Nguồn (`Q-*` / industry pattern / repo), Trạng thái (`chưa chốt` / `đã xác nhận`, or `not decided` / `confirmed`)
5. Body from template §D without the HTML style block, report-meta, or styled table of contents: Mục 1, 2, 3, 4, 4.1, glossary (Thuật ngữ / Nghĩa trong tài liệu), and Mục 6 only when `source.repo_path` is set
6. Traceability matrix (nội bộ — không đưa sang bản giao) — columns: Module, 2.2 / 3.x, Câu trong overview dùng làm ranh giới
7. Feedback disposition — empty on the first write. Columns: Finding, Cách xử lý (chấp nhận / đổi cách viết / bác), Sửa ở đâu, Trích nguồn. One row per finding on a retry

## V — Review (`review-agent`)

- **Input**: draft + business overview + `decisions.md` + job `quality_gate` + `source.repo_path`
- **Output file**: `review_report.md`
- **Must**: Rubric table per [`rubric.md`](rubric.md), retry routing `P`
- **Artifact type**: `Technical Overview`
- **Must not**: Redesign modules or expand the 2.2 list

## W — Writer (`writer-agent`)

- **Input**: Approved draft, `decisions.md`, `templates/technical-overview-template.md`, `templates/document-style.md` §3, job meta
- **Output file**: `technical_overview.md`
- **Must**: Fill §D. Paste document-style §3 CSS, then template §C extra CSS. Keep mục 6 only when the draft has it. Locale per job
- **Must not**: Copy draft-only sections (thông tin bản nháp, ma trận nội bộ, xử lý feedback). Change codes, edges, or capability groups. Add a subsystem
- **Gate**: `user_gate.approved_for_writer: true` and review PASS or PASS_WITH_NOTES, or `override_threshold: true`
- **After write**: delete `technical_overview_draft.md` unless the user said `Keep draft after final`

## User gates (not a role)

Host uses **`AskQuestion`** per [`user-question-pack.md`](user-question-pack.md).

1. **Before P**: assumption pack, unless already resolved
2. **After V**: approve / feedback / override / abort
3. **Different project_name**: archive or overwrite
