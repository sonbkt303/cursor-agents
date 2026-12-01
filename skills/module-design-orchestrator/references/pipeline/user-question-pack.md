# User question pack (SSoT)

Interactive module design **must not** rely on free-text reply commands as the primary UI.

Use Cursor **`AskQuestion`**. Keep `## Checkpoint` in chat. Pair every user gate with one `AskQuestion` call.

Related: [`interactive-mode.md`](interactive-mode.md) | [`job-schema.md`](job-schema.md)

## Language

Skill instructions stay English. Every `prompt` and option `label` in this file is the text the user reads. Emit that text in **Vietnamese**. Option `id` values stay English snake_case.

Technical terms stay in English inside the Vietnamese sentence: module, feature, runtime, database, API, auth, ER, gate, PASS, FAIL, deferred, overview, id, slug, capability group, proposal, draft, pipeline.

Do not paraphrase these prompts into English. When `locale` is `en`, translate the same prompts and labels into English and keep the same option `id`s. Default `locale` is `vi`.

## Who emits AskQuestion

| Runner | When |
|--------|------|
| Skill host (`@module-design-orchestrator`) | Project conflict, scope, platform accept, review gate |
| `orchestrator` (ModuleDesign) | Same gates |

## Project conflict (before any write)

When `artifacts/03-modules/index.yaml` exists and `project_name` ≠ the technical-overview project:

| id | prompt | options |
|----|--------|---------|
| `mod_project_conflict` | Thư mục `artifacts/03-modules/` đang chứa project khác. Bạn muốn làm gì? | `overwrite` (Tôi đã copy thư mục cũ ra ngoài — ghi đè), `abort` (Dừng) |

## Scope (before the job file)

Skip when `scope.resolved` is true **because the user answered** `mod_features`, the single-group now/later question, or a legacy `Scope:` reply. A job file that set `resolved: true` from a host guess does not skip this step. Set `scope.resolved: false` and `interactive.next_role: user_scope`, then show the breakdown and ask again.

Ask the module question first. Ask the feature question only after the module is known. Do not put both in one form. Naming the module in the prompt skips only question 1.

### Feature breakdown (same message, before the form)

The user-visible message lists every mục 4.1 group of the chosen module before the form. One group is one feature. Do not split a node into its own feature. Do not drop a group from the list. The form options are exactly these rows.

| Column | Content |
|--------|---------|
| Group | The 4.1 group name |
| id | English feature id from job-schema.md |
| Inside | Node names from that group's subgraph. These stay inside the feature file |
| Covers | One sentence taken from that module's paragraph |

Then emit the form.

When mục 3 has a single row, skip the module question and record that `Mxx`. When the chosen module has a single 4.1 group, ask `now` (design now) or `later` (defer) instead of a multi-select.

**Question 1** — `allow_multiple: false`. Options are the mục 3 rows. Use each row's `Mxx`, name, and slug as the label. `id` = the `Mxx` code.

| id | prompt |
|----|--------|
| `mod_module` | Lần chạy này thiết kế module nào? |

**Question 2** — `allow_multiple: true`. Options are that module's mục 4.1 groups. `id` is the English feature id from [`job-schema.md`](job-schema.md) (Feature id). The label shows the 4.1 name and the id, for example `Xác thực — auth`. A group the user does not select is `deferred` and has no file.

| id | prompt |
|----|--------|
| `mod_features` | Những feature nào cần thiết kế ngay trong job này? Feature không chọn được ghi là deferred trên overview và không có file. Tên thư mục là id tiếng Anh. |

The host assigns each id before the form. An unlisted label gets a short English kebab-case id. Two groups in one module do not share an id. After the answer, the job stores `name` as the 4.1 label and `id` as the English file name. The user may correct an id in chat only before that feature's first draft exists.

Set `security_sensitive` from the group name. Identity and access groups are true. Monitoring, audit, and reporting (Giám sát, audit, báo cáo) are false.

If the user is adding features on resume, show only groups that are still `deferred`, plus one option: `unchanged` — label `Giữ nguyên — không thêm feature`.

Emit `## Checkpoint` with `Next: platform` or `Next: A` when resolved.

## Platform accept

Skip when `platform.ready` is true. Show this after `platform_proposal.md` exists. One question, `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `mod_platform` | Chấp nhận platform proposal (runtime, database, API, auth)? | `accept` (Chấp nhận và dùng lại cho mọi module), `adjust` (Chỉnh proposal), `abort` (Dừng) |

`accept`: host writes the four accepted rows into `platform_decisions.md` from the proposal. Set `platform.ready: true`. Next is A.

`adjust`: increment `platform.proposal_rounds`. A rewrites the proposal. After round 2, only `accept` and `abort` remain.

Do not accept a proposal that contradicts a fact already stated in the business overview. Stop with an upstream request instead.

## Remove a delivered feature

When a 4.1 group was removed from the technical overview but `features/<id>/feature.md` already exists, stop and ask before deleting that folder and its `feature_draft.md`. One question, `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `mod_remove_feature` | Technical overview đã bỏ capability group `{id}`, nhưng folder `features/{id}/` vẫn còn. Xóa folder này? | `delete` (Xóa folder và draft), `keep` (Giữ folder và dừng), `abort` (Dừng) |

`delete`: remove `features/<id>/` and continue the stale path. `keep` or `abort`: stop. Do not delete the folder.

## Review gate (after V, and after S when S ran)

One `AskQuestion` — **allow_multiple: false**:

| id | prompt | options |
|----|--------|---------|
| `mod_user_gate` | Module gate: {gate}. Overview {module_score}/100. Bước tiếp theo? | See below |

| option `id` | When shown | label |
|-------------|------------|-------|
| `approve_writer` | gate PASS or PASS_WITH_NOTES, and security is PASS, PASS_WITH_NOTES, or skipped | **Duyệt và viết design** |
| `revise_design` | always | **Góp ý design** — sửa draft trong pipeline này |
| `revise_technical` | always | **Đổi technical overview** — capability group hoặc dependency sai |
| `revise_business` | always | **Đổi business overview** — module hoặc fact nghiệp vụ sai |
| `proceed_anyway` | gate FAIL, or security FAIL | **Vẫn viết** (chấp nhận rủi ro) |
| `abort` | always | **Dừng** — giữ artifact để resume |

On `revise_design`, a second `AskQuestion`:

| id | prompt | options |
|----|--------|---------|
| `mod_design_feedback` | Góp ý áp dụng vào đâu? | `module_boundary` (Sai ranh giới module), `data` (Sai ER hoặc table owner), `feature_flow` (Sai flow trong một feature), `stack_local` (Sai quyết định ở module hoặc feature), `other` (Khác — ghi chú thêm trong chat) |

Then:

```yaml
user_gate:
  approved_for_writer: false
  override_threshold: false
  feedback: "<theme + note>"
  feedback_class: design
retry:
  architecture: 0
```

Next is A → V → S if required → this gate again.

On `revise_technical` or `revise_business`: write `upstream_change_request.md`, set `feedback_class` to `technical_source` or `business_source`, set `status: blocked_on_source`, and do not call A.

On `approve_writer` or `proceed_anyway`:

```yaml
user_gate:
  approved_for_writer: true
  feedback: ""
  override_threshold: false  # true if proceed_anyway while the gate or security is FAIL
```

## Legacy text replies (fallback)

Documented in [`interactive-mode.md`](interactive-mode.md#legacy-text-replies-fallback).
