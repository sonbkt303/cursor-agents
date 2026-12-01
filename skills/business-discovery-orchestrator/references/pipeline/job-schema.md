# BusinessDiscoveryJob Schema

Runtime source of truth: [`../../SKILL.md`](../../SKILL.md).

Artifacts: [`artifact-layout.md`](artifact-layout.md). Interactive protocol: [`interactive-mode.md`](interactive-mode.md).

## Emit contract

1. **When**: First block after brief intake (before role outputs), except `single-role`.
2. **Where (chat)**: Fenced YAML under heading `## BusinessDiscoveryJob`.
3. **Where (disk)**: Ghi cùng nội dung vào `artifacts.job` (`job.yaml`) — tạo `output_dir` nếu chưa có.
4. **Gate**: No `domain_context.md` body in chat until job is emitted (per mode rules).

## Disk sync contract

Sau **mỗi** bước có `## Checkpoint`, cập nhật `job.yaml` on disk (merge toàn bộ job, không chỉ patch một field rời).

| Sự kiện | Cập nhật tối thiểu trong `job.yaml` |
|---------|--------------------------------------|
| Job created | Toàn bộ job + `artifacts.*` paths |
| R done | `interactive.completed_roles`, `interactive.next_role`, `blocking_questions` từ research |
| User BLOCKING | `blocking_questions`, `status` (`blocked` ↔ `draft`) |
| B done | `interactive.*`, có thể thêm path draft (implicit) |
| V done | `review.*`, `interactive.next_role` → `user_review` |
| User gate | `user_gate.*`, `status` → `approved_for_write` nếu chốt Writer |
| W done | `status: completed`, `interactive.next_role: done` |
| Retry / abort | `retry.*`, `status` |

**Resume:** Nếu `artifacts/business-discovery/job.yaml` tồn tại, đọc file đó làm nguồn job; echo `## BusinessDiscoveryJob` rút gọn hoặc diff so với transcript nếu cần — không reset manifest trừ khi user bắt đầu job mới.

## Fields

```yaml
job_type: business_discovery
job_id: "<kebab-case-or-uuid>"  # manifest only — not a directory name
trigger: chat

execution_mode: interactive  # interactive | batch | single-role

customer_name: "<optional>"
project_name: "<required>"
industry: "<required or TBD>"
brief: "<user request summary>"
locale: vi  # vi (default) | en — domain_context, draft, and business_overview

status: draft  # draft | blocked | approved_for_write | completed | aborted

output_dir: "artifacts/business-discovery"
template_path: "templates/brd-template.md"

quality_gate:
  score_threshold: 75
  min_dimension_score: 60
  require_user_approve: true

artifacts:
  job: "artifacts/business-discovery/job.yaml"
  domain_context: "artifacts/business-discovery/domain_context.md"
  business_overview_draft: "artifacts/business-discovery/business_overview_draft.md"
  review_report: "artifacts/business-discovery/review_report.md"
  business_overview: "artifacts/business-discovery/business_overview.md"

blocking_questions:
  count: 0
  resolved: true
  answers: []

review:
  overall_score: null
  verdict: null  # PASS | PASS_WITH_NOTES | FAIL
  dimension_scores: {}

user_gate:
  approved_for_writer: false
  override_threshold: false
  feedback: ""

retry:
  research: 0
  ba: 0
  max_per_role: 2

interactive:
  next_role: R  # R | B | V | W | user_blocking | user_review
  completed_roles: []
```

## Status transitions

```text
draft → blocked (unresolved BLOCKING after R)
blocked → draft (user answered)
draft → approved_for_write (V PASS/notes + score + user approve)
approved_for_write → completed (business_overview.md delivered)
* → aborted
```

## Legacy aliases (do not emit in new jobs)

| Legacy | Replacement |
|--------|-------------|
| `BrdDiscoveryJob` | `BusinessDiscoveryJob` |
| `job_type: brd_discovery` | `business_discovery` |
| `artifacts/brd/` | `artifacts/business-discovery/` |
| `brd_draft.md` | `business_overview_draft.md` |
| `BRD_<slug>.md` | `business_overview.md` |
| Subfolder `artifacts/business-discovery/<job_id>/` hoặc `…/<engagement>/…` | Phẳng: `artifacts/business-discovery/` + file cố định |