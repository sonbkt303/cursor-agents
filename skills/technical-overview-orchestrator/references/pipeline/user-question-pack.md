# User question pack (SSoT)

Interactive technical overview **must not** rely on free-text reply commands as the primary UI.

Use Cursor **`AskQuestion`**. Keep `## Checkpoint` in chat. Pair every user gate with one `AskQuestion` call.

Related: [`interactive-mode.md`](interactive-mode.md) | [`job-schema.md`](job-schema.md)

## Who emits AskQuestion

| Runner | When |
|--------|------|
| Skill host (`@technical-overview-orchestrator`) | Before P (assumptions), after V, on project-name conflict |
| `orchestrator` (TechnicalOverview) | Same gates |

## Project conflict (before any write)

When `job.yaml` exists and `project_name` ≠ the business-discovery project:

| id | prompt | options |
|----|--------|---------|
| `tov_project_conflict` | Folder `artifacts/technical-overview/` đang giữ job khác. Bạn muốn làm gì? | `overwrite` (Tôi đã copy folder cũ ra ngoài — ghi đè), `abort` (Dừng) |

This skill does not create `artifacts/technical-overview/<project-slug>/`.

## Assumption pack (before P)

Skip when `blocking_questions.resolved` is true.

One `AskQuestion`, four questions. Each question's last option is the source-of-truth option. `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `Q-sites` | Phạm vi nhà máy / chi nhánh cho phân quyền dữ liệu? | `one_site` (Một nhà máy), `multi_site` (Nhiều nhà máy), `use_overview` (Làm đúng business overview, không thêm giả định) |
| `Q-auth` | Cách đăng nhập ở mức nghiệp vụ? | `local` (Tài khoản nội bộ), `sso` (SSO / tài khoản công ty có sẵn), `undecided` (Chưa chốt — ghi là giả định), `use_overview` (Làm đúng business overview) |
| `Q-approval` | Độ sâu phê duyệt dùng chung? | `single` (Một cấp), `multi` (Nhiều cấp), `use_overview` (Làm đúng business overview) |
| `Q-scope` | Ai được xem số liệu của đơn vị nào? | `by_org` (Theo đơn vị trên cây tổ chức), `company` (Toàn công ty với người được cấp), `use_overview` (Làm đúng business overview) |

Map answers into the job:

```yaml
blocking_questions:
  count: 4
  resolved: true
  answers:
    - id: Q-sites
      selected: [use_overview]
      labels: ["Làm đúng business overview, không thêm giả định"]
      note: ""
```

`undecided` and any option other than `use_overview` is an assumption. P records it as chưa chốt unless the business overview already states that fact. Confirmed answers that match the overview may be written as decisions in `decisions.md` with source `Q-*`.

Emit `## Checkpoint` with `Next: P` when resolved.

## Review gate (after V)

One `AskQuestion` — **allow_multiple: false**:

| id | prompt | options |
|----|--------|---------|
| `tov_user_gate` | Điểm review: {score}/100 — {verdict}. Bạn muốn làm gì tiếp? | See below |

| option `id` | When shown | label |
|-------------|------------|-------|
| `approve_writer` | score ≥ threshold AND verdict PASS or PASS_WITH_NOTES | **Chốt và viết technical overview** |
| `revise_with_feedback` | always | **Góp ý để sửa draft** — hỏi tiếp một câu nội dung |
| `proceed_anyway` | score < threshold OR FAIL | **Vẫn viết** (chấp nhận rủi ro) |
| `abort` | always | **Dừng** — giữ artifact để resume |

After `revise_with_feedback`, a second `AskQuestion`:

| id | prompt | options |
|----|--------|---------|
| `tov_feedback` | Góp ý nằm ở đâu? | `decomposition` (Sai nhóm chức năng trong phân hệ), `dependency` (Sai phụ thuộc), `naming` (Sai tên hoặc mã), `assumption` (Sai giả định), `other` (Khác — mô tả thêm trong chat) |

If the feedback adds, removes, or renames a subsystem, or contradicts the business overview: do not call P. Tell the user to update business discovery first.

On `approve_writer` or `proceed_anyway`:

```yaml
user_gate:
  approved_for_writer: true
  feedback: ""
  override_threshold: false  # true if proceed_anyway below threshold
```

On `revise_with_feedback`:

```yaml
user_gate:
  approved_for_writer: false
  override_threshold: false
  feedback: "<theme + note>"
retry:
  decomposition: 0
```

Then P → V → this gate again.

## Legacy text replies (fallback)

Documented in [`interactive-mode.md`](interactive-mode.md#legacy-text-replies-fallback).
