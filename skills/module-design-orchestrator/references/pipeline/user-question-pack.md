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
| Skill host (`@module-design-orchestrator`) | Project conflict, platform rows, platform file review, coding-convention go-ahead, conventions, convention file review, scope, open choices, review gate, test scenarios |
| `orchestrator` (ModuleDesign) | Same gates |

## Project conflict (before any write)

When `artifacts/03-modules/index.yaml` exists and `project_name` ≠ the technical-overview project:

| id | prompt | options |
|----|--------|---------|
| `mod_project_conflict` | Thư mục `artifacts/03-modules/` đang chứa project khác. Bạn muốn làm gì? | `overwrite` (Tôi đã copy thư mục cũ ra ngoài — ghi đè), `abort` (Dừng) |

## Scope (after platform is ready and conventions are accepted or deferred)

Skip when `scope.resolved` is true **because the user answered** `mod_features`, the single-group now/later question, or a legacy `Scope:` reply. A job file that set `resolved: true` from a host guess does not skip this step. Set `scope.resolved: false` and `interactive.next_role: user_scope`, then show the breakdown and ask again.

Do not ask scope while `platform.ready` is false or `conventions.status` is `open`.

Ask the module question first. Ask the feature question only after the module is known. Do not put the module question and the feature question in one form. The note question rides with the feature question. Naming the module in the prompt skips only question 1.

### Module recommendation (same message, before question 1)

Name one module from mục 3. It is the first row that is not `completed` on `index.yaml` and whose mục 4 upstream modules are `completed` or absent. If several qualify, pick the one the most other modules depend on. State the id, the name, and that dependency reason in one sentence. The form still lists every mục 3 row. Do not omit a row. Do not invent a module.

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

In the same AskQuestion call, after `mod_features` or the single-group now/later question, add one note question. `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `mod_scope_note` | Ghi chú cho đợt thiết kế này? Gõ vào Other. Ghi chú không thêm, không gộp, và không đổi tên feature. | `none` (Không ghi chú) |

`none` stores `scope.note` as empty. **Other** stores that text as `scope.note`. **Other** is one sentence of emphasis. It is not a new feature list.

A note that adds, drops, merges, splits, or renames a 4.1 group is `technical_source`. Write `upstream_change_request.md`, set the new job to `blocked_on_source`, and do not open choices. Examples: gộp hai nhóm thành một feature, tách đăng nhập ra khỏi xác thực, đổi tên nhóm. A note such as `ưu tiên luồng đăng nhập` stays `scope.note` and passes to the design turn as emphasis inside the existing groups.

Set `security_sensitive` from the group name. Identity and access groups are true. Monitoring, audit, and reporting (Giám sát, audit, báo cáo) are false.

If the user is adding features on resume, show only groups that are still `deferred`, plus one option: `unchanged` — label `Giữ nguyên — không thêm feature`.

Emit `## Checkpoint` with `Next: user_choices` or `Next: A` when resolved. `Next: blocked_on_source` when the note changes a 4.1 group.

## Platform rows

Skip when `platform.ready` is true. This gate runs before the module question. Show the row questions after `platform_proposal.md` exists. If `platform_decisions.md` already exists and the four rows are `pending`, skip the row questions and ask `mod_platform_review`.

One `AskQuestion` call contains one question per row whose `status` is `open`. `allow_multiple: false` on each. Question `id` is `mod_platform_` plus the row id in snake_case (`P-runtime` → `mod_platform_p_runtime`).

The form always offers **Other**. **Other** is one value for that row, such as `PostgreSQL 16`. It is not a rewrite of the file.

| option `id` | label |
|-------------|-------|
| `recommended` | Giữ đề xuất: {recommended} |
| `alternative` | Phương án kia: {rejected} |
| `abort` | Dừng |

The prompt names the area. Example: `Runtime nào cho cả project?`

Before the form, one sentence lists rows marked `Uncertain: yes`.

`recommended`: set that index row to `pending`. `chosen` is the recommendation. `rejected` is the rejected option. Do not increment `rounds`.

`alternative`: set `pending`, swap `chosen` and `rejected`. Do not increment `rounds`.

`abort`: stop. Keep `index.yaml`.

**Other**, when `rounds` is below 3: increment `rounds`, leave the row `open`, and have A rewrite only that section. Recommend becomes the **Other** text. Reject becomes the previous recommendation. Why is that the user specified this value. Ask that row again.

**Other** when `rounds` is already 3: do not call A. Stop and summarize the four rows. The form for that row is `recommended` (Giữ đề xuất hiện tại) or `abort`.

When all four rows are `pending` and `platform_decisions.md` does not exist, do not ask another row question. The host writes the bullet file from each row's `chosen` value, deletes `platform_proposal.md`, leaves `ready` false, and leaves the rows `pending`. Then ask the review question. On resume, if that file exists, `ready` is false, and all four rows are `pending`, ask the review question and do not write a new proposal.

One question, `allow_multiple: false`. The form always offers **Other**. **Other** is one bullet, such as `P-database: PostgreSQL 17`. It is not a rewrite of the whole file.

| id | prompt | options |
|----|--------|---------|
| `mod_platform_review` | Đã hài lòng với `platform_decisions.md` hiện tại chưa? Muốn sửa thì gõ vào Other, ví dụ `P-database: PostgreSQL 17`. | `yes` (Hài lòng, chốt), `no` (Chưa, cần sửa), `abort` (Dừng) |

`yes` with empty **Other**: set `platform.ready` true and each row `status` to `accepted`. Then ask `mod_platform_next` when `conventions.status` is `open`. Otherwise ask `mod_module` in this same response.

`yes` or `no` with **Other**, when `review_rounds` is below 3: treat it as an edit. Apply it only when it names one of the four IDs and the new value matches the bullet rules in `job-schema.md`. Update that bullet and that row's `chosen`. Increment `platform.review_rounds`. Ask `mod_platform_review` again. Do not set `ready`.

`no` with empty **Other**: do not edit and do not increment `review_rounds`. Ask `mod_platform_review` again.

**Other** that names no ID, drops the major version of runtime or database, or contains more than one technology: do not edit and do not increment `review_rounds`. Ask again, and say which rule failed.

When `review_rounds` is already 3: do not edit. The options are `yes` and `abort` only. **Other** does not change the file.

`abort`: stop. Keep the file. Leave `ready` false.

Do not confirm a file that contradicts a fact already stated in the business overview. Write `artifacts/03-modules/upstream_change_request.md`, set `index.yaml` `blocked_on_source: true`, and stop.

After `ready` is true and `conventions.status` is `open`, one question, `allow_multiple: false`. Do not write `coding_convention_proposal.md` in this turn.

| id | prompt | options |
|----|--------|---------|
| `mod_platform_next` | Làm bước define coding convention nhé? | `start` (Làm coding convention), `defer` (Để sau — không chặn design), `abort` (Dừng) |

`start`: next role is `conventions`. The next turn writes `coding_convention_proposal.md`.

`defer`: set `conventions.status` to `deferred`. Set the Status line of `coding_conventions.md` to `deferred`, creating that file from the template when it is missing. Ask `mod_module` in this same response.

`abort`: stop. Platform stays ready. Conventions stay `open`. Resume asks `mod_platform_next` again.

## Conventions

Skip when `conventions.status` is `accepted` or `deferred`. Run only after `platform.ready` is true and the user answered `mod_platform_next` with `start` (or conventions were already due on resume). Show the section questions after `coding_convention_proposal.md` exists. If `coding_conventions.md` has `Status: open` and every section is `pending`, skip the section questions and ask `mod_conventions_review`.

One question per section whose `status` is `open`. `allow_multiple: false`. Question ids: `mod_convention_naming`, `mod_convention_source_tree`, `mod_convention_errors_logs_tests`.

| option `id` | label |
|-------------|-------|
| `recommended` | Giữ đề xuất |
| `alternative` | Phương án kia |
| `abort` | Dừng |

**Other** is the replacement text for that section. The same three-rewrite cap as a platform row applies. A rewrites only that section.

When every section is `pending` and `coding_conventions.md` is not already the review copy, the host writes that file with `Status: open` and the three section bodies, deletes `coding_convention_proposal.md`, and leaves `conventions.status` at `open`. Then ask the review question. On resume, if `Status: open`, every section is `pending`, and `conventions.status` is `open`, ask the review question and do not write a new proposal.

One question, `allow_multiple: false`. **Other** is the replacement text for one section, and it names the section (`naming`, `source_tree`, or `errors_logs_tests`).

| id | prompt | options |
|----|--------|---------|
| `mod_conventions_review` | Đã hài lòng với `coding_conventions.md` hiện tại chưa? Muốn sửa thì gõ vào Other và nêu tên mục. | `yes` (Hài lòng, chốt), `no` (Chưa, cần sửa), `defer` (Để sau — không chặn design), `abort` (Dừng) |

`yes` with empty **Other**: set `Status: accepted` and `conventions.status` to `accepted`. Set each section `status` to `accepted`. Ask `mod_module` in this same response.

`defer`: set `Status: deferred` and `conventions.status` to `deferred`. Ask `mod_module` in this same response. Empty sections are allowed on defer.

`yes` or `no` with **Other**, when `review_rounds` is below 3: replace that one section. Increment `conventions.review_rounds`. Leave `Status: open`. Ask `mod_conventions_review` again. An **Other** that changes runtime, database, API style, or the auth mechanism does not edit this file. Tell the user that change is `Adjust platform`.

`no` with empty **Other**: do not edit and do not increment `review_rounds`. Ask again.

When `review_rounds` is already 3: do not edit. The options are `yes`, `defer`, and `abort`. **Other** does not change the file.

`abort`: stop. Keep the file at `Status: open`.

`Conventions: resume` sets `conventions.status` to `open`, sets `review_rounds` to 0, sets every section to `open`, deletes `coding_conventions.md`, and returns to the proposal.

When `Adjust platform` runs and conventions were `accepted`, set `conventions.status` to `open` after the new platform file is confirmed. `deferred` stays `deferred`.

## Remove a delivered feature

When a 4.1 group was removed from the technical overview but `features/<id>/feature.md` already exists, stop and ask before deleting that folder and its `feature_draft.md`. One question, `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `mod_remove_feature` | Technical overview đã bỏ capability group `{id}`, nhưng folder `features/{id}/` vẫn còn. Xóa folder này? | `delete` (Xóa folder và draft), `keep` (Giữ folder và dừng), `abort` (Dừng) |

`delete`: remove `features/<id>/` and continue the stale path. `keep` or `abort`: stop. Do not delete the folder.

## Open choices (after scope, before drafts)

Skip when `choices.resolved` is true and every current `in_scope` id is in `choices.for_features`.

A writes `choice_proposal.md` only. The host does not invent rows. No module draft and no feature draft in this turn.

Each row is a parameter the accepted platform rows did not set:

| Who uses it | Section in the proposal | Stored later in |
|-------------|-------------------------|-----------------|
| Two or more `in_scope` features | `## Module` | Module overview, mục 3 |
| One `in_scope` feature | `## Feature: <id>` | That feature, mục 5 |

Do not propose runtime, database, API style, or the auth mechanism. Those are the accepted `P-runtime`, `P-database`, `P-api`, and `P-auth` rows. A login feature does not ask JWT or server session again. It may ask a parameter those rows left open, such as access lifetime, and only in the section that owns it.

A deferred feature adds no row. One recommended value and one rejected value per row. When nothing is open, the file is `Open: none` and the tables are omitted. The host then sets `choices.resolved: true`, sets `choices.for_features` to the current `in_scope` ids, and does not call AskQuestion.

When `Open` is a count, one `AskQuestion` call contains one question per row. `allow_multiple: false` on each. Question `id` is `mod_choice_` plus the row id in snake_case (`M-access-ttl` → `mod_choice_m_access_ttl`).

| option `id` | label |
|-------------|-------|
| `recommended` | Giữ đề xuất: {recommended} |
| `alternative` | Phương án kia: {rejected} |
| `undecided` | Để chưa chốt |

The prompt names the decision, the layer, and where it will be written. Module example: `Access token hết hạn sau bao lâu? Ghi một dòng ở module overview, mục 3.` Feature example: `Khóa đăng nhập sau bao nhiêu lần sai? Ghi ở feature login, mục 5.`

On answer, append one `choices.accepted` row (`id`, `layer`, `feature_id`, `decision`, `chosen`, `rejected`, `status`). `recommended` stores the recommended value with `status: accepted`. `alternative` stores the rejected value as `chosen`, and the recommended value as `rejected`, with `status: accepted`. `undecided` stores `chosen: chưa chốt` when `locale` is `vi` (`not decided` when `en`) and `status: undecided`. Then set `choices.resolved: true` and `choices.for_features` to the current `in_scope` ids. Next is the design turn.

The design turn writes each `accepted` row into the one layer above, with the rejected value kept. An `undecided` row stays in that same section and in the assumptions table. Every other file cites the ID and does not copy `chosen`. Platform rows are cited as `P-runtime`, `P-database`, `P-api`, and `P-auth` with no chosen value copied down.

A later proposal, after a new `in_scope` feature, lists only new rows. It does not ask an ID already in `choices.accepted`.

To change runtime, database, API style, or the auth mechanism, the user says `Adjust platform` instead of answering this form. The host sets `platform.ready` false, clears `choices.accepted`, sets `choices.resolved` false, and returns to the platform proposal. Accepted conventions return to `open` after the new platform is accepted. Deferred conventions stay deferred.

## Review gate (after V, and after S when S ran)

### Tóm tắt (same message, before the form)

Emit `## Tóm tắt` in the job `locale` (default Vietnamese). Technical terms stay in English. This block is chat only. Do not write a file and do not paste a styled draft.

1. Module gate and the overview score.
2. One line per scored file: id, score, verdict.
3. Security verdict, or `Security: skipped`.
4. Each Critical or High finding in one line, or `Không có finding Critical hoặc High`.
5. Stored decisions by ID and home. Platform lines are `P-runtime`, `P-database`, `P-api`, `P-auth`, plus any accepted integration ID, each with its chosen value so the user can react. Module mục 3 and feature mục 5 lines show the ID, the home, and the chosen value. Do not add a second menu for a platform mechanism.

Then the form. The form is the answer. Changing a platform mechanism is `Adjust platform`, not `revise_design`.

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

Next is A → V → S if required → this gate again. A edits the row that owns the decision. It does not copy `chosen` into a second file and does not reopen the choices form.

On `revise_technical` or `revise_business`: write `upstream_change_request.md`, set `feedback_class` to `technical_source` or `business_source`, set `status: blocked_on_source`, and do not call A.

On `approve_writer` or `proceed_anyway`:

```yaml
user_gate:
  approved_for_writer: true
  feedback: ""
  override_threshold: false  # true if proceed_anyway while the gate or security is FAIL
```

## Test scenarios (after design finals exist)

A candidate is an in-scope feature that is not in `tests.skipped`, and either `features/<id>/test_scenarios.md` is missing or the id is in `tests.stale`. A missing `tests` key means both lists are empty.

Skip this form when there is no candidate. Set `status: completed` and `interactive.next_role: done`.

When design **W** just finished and a candidate remains, ask in that same response. Do not write a test draft in that turn. On resume of a `completed` job, a new candidate sets `status: tests` and asks. That question does not reopen the design.

List the candidate ids and the 4.1 names in the message above the form. One sentence says the design file stays as it is. A stale id is marked `design đã đổi`.

**Question 1** — `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `mod_test_scenarios` | Các feature sau đã chốt design và chưa có test case: {ids}. Viết `test_scenarios.md`? | `write` (Viết test case), `skip` (Bỏ qua — không nhắc lại các feature này), `abort` (Dừng) |

When every candidate is stale, the prompt is: `Design của các feature sau đã đổi: {ids}. Viết lại test_scenarios.md?` When the list mixes missing files and stale files, use both sentences.

`write` with one candidate: set `tests.selected` to that id, `tests.status` to `drafting`, and `interactive.next_role` to `test_draft`. The next turn writes the draft.

`write` with more than one candidate: ask question 2 in this same response.

`skip`: append every current candidate to `tests.skipped`, set `tests.status` to `skipped`, set `status: completed`, and set `interactive.next_role` to `done`. Name one unfinished module.

`abort`: stop. Keep `status: tests` and `interactive.next_role: user_tests`. Resume asks this question again.

**Question 2** — only after `write` when more than one candidate remains. `allow_multiple: true`. Options are those candidates. `id` is the English feature id. The label is `{id} — {4.1 name}`.

| id | prompt |
|----|--------|
| `mod_test_features` | Viết test case cho những feature nào? Feature không chọn được ghi là bỏ qua và không bị hỏi lại. |

Selected ids become `tests.selected`. Unselected candidates are appended to `tests.skipped`. An empty selection is `skip`. Then `interactive.next_role` is `test_draft`.

### Test draft review

Ask after `test_scenarios_draft.md` exists for every id in `tests.selected`. One question, `allow_multiple: false`. The form always offers **Other**. **Other** is a revision note for one feature, and it names that feature id.

| id | prompt | options |
|----|--------|---------|
| `mod_test_review` | Đã hài lòng với bản nháp test case chưa? Muốn sửa thì gõ vào Other và nêu feature id. | `yes` (Hài lòng, viết file), `no` (Chưa, cần sửa), `abort` (Dừng) |

`yes` with empty **Other**: set `interactive.next_role` to `test_write`. The next turn writes `test_scenarios.md` for each selected id, deletes `test_scenarios_draft.md` unless the user said `Keep draft after final`, adds those ids to `tests.delivered`, and removes them from `tests.stale` and from `tests.selected`. Ask `mod_test_scenarios` again when a candidate remains. Otherwise set `status: completed` and `interactive.next_role: done`.

`yes` or `no` with **Other**, when `tests.review_rounds` is below 3: rewrite only the named feature's draft. Increment `tests.review_rounds`. Leave `tests.status` at `review`. Ask `mod_test_review` again. An **Other** that names no selected id does not edit and does not increment the round. When only one feature is in `tests.selected`, a note without an id still revises that feature.

`no` with empty **Other**: do not edit and do not increment `tests.review_rounds`. Ask again.

When `tests.review_rounds` is already 3: do not edit. The options are `yes` and `abort`. **Other** does not change the draft.

`abort`: stop. Keep the drafts. Leave `status: tests` and `interactive.next_role: user_test_review`.

The draft uses `templates/test-scenarios-template.md` §B and §D without CSS. The styled file pastes `templates/document-style.md` §3 and drops the draft info table. Scenarios are main flow, minor flow, and edge case. The source is that feature's `feature.md` only. Review does not score either test file.

## Legacy text replies (fallback)

Documented in [`interactive-mode.md`](interactive-mode.md#legacy-text-replies-fallback).
