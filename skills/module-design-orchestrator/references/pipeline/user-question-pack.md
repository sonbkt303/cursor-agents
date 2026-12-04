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
| Skill host (`@module-design-orchestrator`) | Project conflict, platform rows, platform file review, API-contract go-ahead and file review, coding-convention go-ahead, conventions, convention file review, **design-system go-ahead**, design-system sections and file review, **`mod_ds_preview_sync` after the design system is accepted and `design_system.previews_dirty`**, **main-layout go-ahead** (only when the design system is accepted), main-layout sections and file review, the module-menu question, scope, open choices, review gate, **consistency after an accepted change**, **flow preview (`mod_ui_preview` / `mod_ui_features` / `mod_ui_review`) after the consistency gate is `clear` or `stopped` and `design_system.status` is `accepted`**, test scenarios only after the preview gate is settled |
| `orchestrator` (ModuleDesign) | Same gates, including consistency and flow preview — **do not end the turn after Writer without the consistency gate, `mod_ds_preview_sync` when `previews_dirty`, and `mod_ui_preview` when that gate is `clear` or `stopped` and a draw candidate remains** |

## Project conflict (before any write)

When `artifacts/03-modules/index.yaml` exists and `project_name` ≠ the technical-overview project:

| id | prompt | options |
|----|--------|---------|
| `mod_project_conflict` | Thư mục `artifacts/03-modules/` đang chứa project khác. Bạn muốn làm gì? | `overwrite` (Tôi đã copy thư mục cũ ra ngoài — ghi đè), `abort` (Dừng) |

## Scope (after platform is ready, conventions and the design system are accepted or deferred, and the main layout is accepted or deferred or the design system is deferred)

Skip when `scope.resolved` is true **because the user answered** `mod_features`, the single-group now/later question, or a legacy `Scope:` reply. A job file that set `resolved: true` from a host guess does not skip this step. Set `scope.resolved: false` and `interactive.next_role: user_scope`, then show the breakdown and ask again.

Do not ask scope while `platform.ready` is false, `contract.status` is `open`, `conventions.status` is `open`, or `design_system.status` is `open`. Do not ask scope while `design_system.status` is `accepted` and `layout.status` is `open`.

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

Skip when `platform.ready` is true. This gate runs before the contract question and the module question. Show the row questions after `A-foundation/platform_proposal.md` exists. If `A-foundation/platform_decisions.md` already contains every pending `chosen` value, `ready` is false, and no required row is `open`, skip the row questions and ask `mod_platform_review`.

A row already `accepted` is not asked. On resume, bullets already in the file stay `accepted`. Missing required IDs are `open`. A missing `platform.frontend` is `undecided`.

One `AskQuestion` call contains one question per row whose `status` is `open`, except the three frontend rows while `platform.frontend` is `undecided`. `allow_multiple: false` on each. Question `id` is `mod_platform_` plus the row id in snake_case (`P-runtime` → `mod_platform_p_runtime`, `P-frontend-build` → `mod_platform_p_frontend_build`).

While `platform.frontend` is `undecided`, the same call also contains `mod_platform_frontend` and does not contain `mod_platform_p_frontend`, `mod_platform_p_frontend_build`, or `mod_platform_p_frontend_style`.

The form always offers **Other**. **Other** is one value for that row, such as `PostgreSQL 16`. It is not a rewrite of the file.

| option `id` | label |
|-------------|-------|
| `recommended` | Giữ đề xuất: {recommended} |
| `alternative` | Phương án kia: {rejected} |
| `abort` | Dừng |

| question `id` | prompt |
|---------------|--------|
| `mod_platform_p_infra` | Hạ tầng chạy ứng dụng nào cho cả project? |
| `mod_platform_p_database` | Database nào cho cả project? |
| `mod_platform_p_runtime` | Runtime nào cho backend? |
| `mod_platform_p_backend` | Framework backend nào? |
| `mod_platform_p_api` | Kiểu API nào? |
| `mod_platform_p_auth` | Cơ chế auth nào? |
| `mod_platform_p_frontend` | UI framework nào? |
| `mod_platform_p_frontend_build` | Công cụ build frontend nào? |
| `mod_platform_p_frontend_style` | Cách viết style nào? |
| `mod_platform_frontend` | Project có giao diện frontend không? |

`mod_platform_frontend` options, `allow_multiple: false`:

| option `id` | label |
|-------------|-------|
| `yes` | Có — chọn stack frontend |
| `defer` | Không có frontend |
| `abort` | Dừng |

Before the form, one sentence lists rows marked `Uncertain: yes`.

`recommended`: set that index row to `pending`. `chosen` is the recommendation. `rejected` is the rejected option. Do not increment `rounds`.

`alternative`: set `pending`, swap `chosen` and `rejected`. Do not increment `rounds`.

`yes` on `mod_platform_frontend`: set `platform.frontend` to `yes`. Leave the three frontend rows `open`. The next turn asks those three rows. Do not write `A-foundation/platform_decisions.md` in this turn.

`defer` on `mod_platform_frontend`: set `platform.frontend` to `deferred` and `P-frontend`, `P-frontend-build`, and `P-frontend-style` to `deferred`. Leave `chosen` empty. Those three bullets are omitted from the file.

`abort`: stop. Keep `index.yaml`.

**Other**, when `rounds` is below 6: increment `rounds`, leave the row `open`, and have A rewrite only that section. Recommend becomes the **Other** text. Reject becomes the previous recommendation. Why is that the user specified this value. Ask that row again.

**Other** when `rounds` is already 6: do not call A. Stop and summarize the open rows. The form for that row is `recommended` (Giữ đề xuất hiện tại) or `abort`.

When no required row is `open`, `platform.frontend` is not `undecided`, and at least one row is `pending`, do not ask another row question. The host writes `A-foundation/platform_decisions.md` from each pending row's `chosen` value, in the order in `job-schema.md`. An existing file keeps bullets whose row is already `accepted`. Deferred frontend IDs are omitted. `P-error` and `P-pagination` are removed when the host writes the file. Keep `A-foundation/platform_proposal.md`, leave `ready` false, and leave pending rows `pending`. Then ask the review question. On resume, if that file already contains every pending `chosen` value, `ready` is false, and no required row is `open`, ask the review question and do not write a new proposal.

One question, `allow_multiple: false`. The form always offers **Other**. **Other** is one bullet, such as `P-database: PostgreSQL 17`. It is not a rewrite of the whole file.

| id | prompt | options |
|----|--------|---------|
| `mod_platform_review` | Đã hài lòng với `A-foundation/platform_decisions.md` hiện tại chưa? Muốn sửa thì gõ vào Other, ví dụ `P-database: PostgreSQL 17`. | `yes` (Hài lòng, chốt), `no` (Chưa, cần sửa), `abort` (Dừng) |

`yes` with empty **Other**: set `platform.ready` true, set each non-deferred row `status` to `accepted`, and delete `A-foundation/platform_proposal.md`. Then ask `mod_contract_next` when `contract.status` is `open`. Otherwise ask `mod_platform_next` when `conventions.status` is `open`. Otherwise ask `mod_module` in this same response.

`yes` or `no` with **Other**, when `review_rounds` is below 6: treat it as an edit. Apply it only when it names one required ID that is not deferred and the new value matches the bullet rules in `job-schema.md`. Update that bullet and that row's `chosen`. Increment `platform.review_rounds`. Ask `mod_platform_review` again. Do not set `ready`.

`no` with empty **Other**: do not edit and do not increment `review_rounds`. Ask `mod_platform_review` again.

**Other** that names no ID, names a deferred frontend ID, drops a required major version, or contains more than one technology: do not edit and do not increment `review_rounds`. Ask again, and say which rule failed.

When `review_rounds` is already 6: do not edit. The options are `yes` and `abort` only. **Other** does not change the file.

`abort`: stop. Keep the file. Leave `ready` false.

Do not confirm a file that contradicts a fact already stated in the business overview. Write `artifacts/03-modules/upstream_change_request.md`, set `index.yaml` `blocked_on_source: true`, and stop.

## API contract

Skip when `contract.status` is `accepted` or `deferred`. Run only after `platform.ready` is true. Ask the go-ahead before any proposal. Do not write `A-foundation/api_contract_proposal.md` in the turn that confirms the platform.

| id | prompt | options |
|----|--------|---------|
| `mod_contract_next` | Làm bước define API contract giữa backend và frontend nhé? | `start` (Làm API contract), `defer` (Để sau — không chặn design), `abort` (Dừng) |

`start`: next role is `contract`. The next turn writes `A-foundation/api_contract_proposal.md`.

`defer`: set `contract.status` to `deferred`. Set the Status line of `A-foundation/api_contract.md` to `deferred`, creating that file from the template when it is missing. Delete `A-foundation/api_contract_proposal.md` when that file exists. Then ask `mod_platform_next` when `conventions.status` is `open`. Otherwise ask `mod_module` in this same response.

`abort`: stop. Platform stays ready. The contract stays `open`. Resume asks `mod_contract_next` again.

Show the section questions after `A-foundation/api_contract_proposal.md` exists. If `A-foundation/api_contract.md` has `Status: open` and every section is `pending`, skip the section questions and ask `mod_contract_review`.

One question per section whose `status` is `open`. `allow_multiple: false`. Question ids: `mod_contract_success`, `mod_contract_error`, `mod_contract_codes`, `mod_contract_pagination`.

| option `id` | label |
|-------------|-------|
| `recommended` | Giữ đề xuất |
| `alternative` | Phương án kia |
| `abort` | Dừng |

| question `id` | prompt |
|---------------|--------|
| `mod_contract_success` | Cấu trúc JSON khi API thành công? |
| `mod_contract_error` | Cấu trúc JSON khi API lỗi? |
| `mod_contract_codes` | Quy tắc mã lỗi dùng chung? |
| `mod_contract_pagination` | Cách list API phân trang? |

**Other** is the replacement text for that section. The same three-rewrite cap as a platform row applies. A rewrites only that section. Empty **Other** with `recommended` keeps the default in `job-schema.md`: fields `error`, `data`, `message`, `detail`; success has `error` null and `message` `success`; codes are `common_001` or `auth_001`, not `auth.validation_failed`.

When every section is `pending` and `A-foundation/api_contract.md` is not already the review copy, the host writes that file with `Status: open` and the four section bodies, keeps `A-foundation/api_contract_proposal.md`, and leaves `contract.status` at `open`. Then ask the review question. On resume, if `Status: open`, every section is `pending`, and `contract.status` is `open`, ask the review question and do not write a new proposal.

One question, `allow_multiple: false`. **Other** is the replacement text for one section, and it names the section (`success`, `error`, `codes`, or `pagination`).

| id | prompt | options |
|----|--------|---------|
| `mod_contract_review` | Đã hài lòng với `A-foundation/api_contract.md` hiện tại chưa? Muốn sửa thì gõ vào Other và nêu tên mục. | `yes` (Hài lòng, chốt), `no` (Chưa, cần sửa), `defer` (Để sau — không chặn design), `abort` (Dừng) |

`yes` with empty **Other**: set `Status: accepted` and `contract.status` to `accepted`. Set each section `status` to `accepted`. Delete `A-foundation/api_contract_proposal.md`. Then ask `mod_platform_next` when `conventions.status` is `open`. Otherwise ask `mod_module` in this same response.

`defer`: set `Status: deferred` and `contract.status` to `deferred`. Delete `A-foundation/api_contract_proposal.md`. Then ask `mod_platform_next` when `conventions.status` is `open`. Otherwise ask `mod_module` in this same response. Empty sections are allowed on defer.

`yes` or `no` with **Other**, when `review_rounds` is below 6: replace that one section. Increment `contract.review_rounds`. Leave `Status: open`. Ask `mod_contract_review` again. An **Other** that changes a stack row does not edit this file. Tell the user that change is `Adjust platform`.

`no` with empty **Other**: do not edit and do not increment `review_rounds`. Ask again.

When `review_rounds` is already 6: do not edit. The options are `yes`, `defer`, and `abort`. **Other** does not change the file.

`abort`: stop. Keep the file at `Status: open`.

`Contract: resume` sets `contract.status` to `open`, sets `review_rounds` to 0, sets every section to `open`, deletes `A-foundation/api_contract.md`, and returns to the proposal.

After the contract is `accepted` or `deferred` and `conventions.status` is `open`, one question, `allow_multiple: false`. Do not write `A-foundation/coding_convention_proposal.md` in this turn.

| id | prompt | options |
|----|--------|---------|
| `mod_platform_next` | Làm bước define coding convention nhé? | `start` (Làm coding convention), `defer` (Để sau — không chặn design), `abort` (Dừng) |

`start`: next role is `conventions`. The next turn writes `A-foundation/coding_convention_proposal.md`.

`defer`: set `conventions.status` to `deferred`. Set the Status line of `A-foundation/coding_conventions.md` to `deferred`, creating that file from the template when it is missing. Delete `A-foundation/coding_convention_proposal.md` when that file exists. Ask `mod_module` in this same response.

`abort`: stop. Platform stays ready. The contract stays as confirmed. Conventions stay `open`. Resume asks `mod_platform_next` again.

## Conventions

Skip when `conventions.status` is `accepted` or `deferred`. Run only after `platform.ready` is true, the contract is `accepted` or `deferred`, and the user answered `mod_platform_next` with `start` (or conventions were already due on resume). Show the section questions after `A-foundation/coding_convention_proposal.md` exists. If `A-foundation/coding_conventions.md` has `Status: open` and every section is `pending`, skip the section questions and ask `mod_conventions_review`.

One question per section whose `status` is `open`. `allow_multiple: false`. Question ids: `mod_convention_naming`, `mod_convention_source_tree`, `mod_convention_errors_logs_tests`.

| option `id` | label |
|-------------|-------|
| `recommended` | Giữ đề xuất |
| `alternative` | Phương án kia |
| `abort` | Dừng |

**Other** is the replacement text for that section. The same three-rewrite cap as a platform row applies. A rewrites only that section.

When every section is `pending` and `A-foundation/coding_conventions.md` is not already the review copy, the host writes that file with `Status: open` and the three section bodies, keeps `A-foundation/coding_convention_proposal.md`, and leaves `conventions.status` at `open`. Then ask the review question. On resume, if `Status: open`, every section is `pending`, and `conventions.status` is `open`, ask the review question and do not write a new proposal.

One question, `allow_multiple: false`. **Other** is the replacement text for one section, and it names the section (`naming`, `source_tree`, or `errors_logs_tests`).

| id | prompt | options |
|----|--------|---------|
| `mod_conventions_review` | Đã hài lòng với `A-foundation/coding_conventions.md` hiện tại chưa? Muốn sửa thì gõ vào Other và nêu tên mục. | `yes` (Hài lòng, chốt), `no` (Chưa, cần sửa), `defer` (Để sau — không chặn design), `abort` (Dừng) |

`yes` with empty **Other**: set `Status: accepted` and `conventions.status` to `accepted`. Set each section `status` to `accepted`. Delete `A-foundation/coding_convention_proposal.md`. Ask `mod_design_system_next` when the design system is `open`. When the design system is already `accepted` and `layout.status` is `open`, ask `mod_layout_next`. Otherwise ask `mod_module` in this same response.

`defer`: set `Status: deferred` and `conventions.status` to `deferred`. Delete `A-foundation/coding_convention_proposal.md`. Ask `mod_design_system_next` when the design system is `open`. When the design system is already `accepted` and `layout.status` is `open`, ask `mod_layout_next`. Otherwise ask `mod_module` in this same response. Empty sections are allowed on defer.

`yes` or `no` with **Other**, when `review_rounds` is below 6: replace that one section. Increment `conventions.review_rounds`. Leave `Status: open`. Ask `mod_conventions_review` again. An **Other** that changes a stack row does not edit this file. Tell the user that change is `Adjust platform`. An **Other** that changes a success envelope, error envelope, error code, or pagination shape does not edit this file. Tell the user that change is `Contract: resume`.

`no` with empty **Other**: do not edit and do not increment `review_rounds`. Ask again.

When `review_rounds` is already 6: do not edit. The options are `yes`, `defer`, and `abort`. **Other** does not change the file.

`abort`: stop. Keep the file at `Status: open`.

`Conventions: resume` sets `conventions.status` to `open`, sets `review_rounds` to 0, sets every section to `open`, deletes `A-foundation/coding_conventions.md`, and returns to the proposal.

When `Adjust platform` runs and the contract was `accepted`, set `contract.status` to `open`, set `contract.review_rounds` to 0, and set every contract section to `open` after the new platform file is confirmed. A `deferred` contract stays deferred. When conventions were `accepted`, set `conventions.status` to `open`, set `conventions.review_rounds` to 0, and set every convention section to `open` after the new platform file is confirmed. A `deferred` convention stays deferred. When the design system was `accepted`, set `design_system.status` to `open` after the new platform file is confirmed and delete `B-design-system/`. A `deferred` design system stays deferred. When the main layout was `accepted`, set `layout.status` to `open` after the new platform file is confirmed and delete `C-main-layout/`. A `deferred` layout stays deferred.


## Design system

Skip when `design_system.status` is `accepted` or `deferred`. Run only after conventions are `accepted` or `deferred`. Show the section questions after `B-design-system/design_system_proposal.md` exists. If `B-design-system/design-system.md` has `Status: open` and every section is `pending`, skip the section questions and ask `mod_design_system_review`.

The go-ahead is one question, `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `mod_design_system_next` | Làm design system cho giao diện minh họa nhé? File này là nguồn token và component. Feature HTML sau này chỉ được ghép từ đó, và bám `P-frontend-style`. | `start` (Làm design system), `defer` (Để sau — không chặn design), `abort` (Dừng) |

`start` leads to the proposal on the next turn. `defer` sets `design_system.status` to `deferred`, deletes `B-design-system/design_system_proposal.md` when that file exists, and asks `mod_module`. `abort` stops.

One question per section whose `status` is `open`. `allow_multiple: false`. Question ids: `mod_design_tokens`, `mod_design_components`, `mod_design_preview`. Do not add a question per component. The Components proposal is the minimum kit in `job-schema.md`. An **Other** that names a missing group, such as toast, button sizes, or dialog spacing, edits that one section.

| option `id` | label |
|-------------|-------|
| `recommended` | Giữ đề xuất |
| `alternative` | Phương án kia |
| `abort` | Dừng |

**Other** is the replacement text for that section. A rewrites only that section, at most 6 times.

When every section is `pending` and the review copy does not exist yet, the host writes `B-design-system/design-system.md`, `theme.css`, and `catalog.html`, keeps `B-design-system/design_system_proposal.md`, and leaves `design_system.status` at `open`. Then ask the review question.

| id | prompt | options |
|----|--------|---------|
| `mod_design_system_review` | Đã hài lòng với design system hiện tại chưa? Muốn sửa thì gõ vào Other và nêu tên mục (`tokens`, `components`, hoặc `preview`). | `yes` (Hài lòng, chốt), `no` (Chưa, cần sửa), `defer` (Để sau — không chặn design), `abort` (Dừng) |

`yes` with empty **Other**: set `Status: accepted` and `design_system.status` to `accepted`. Delete `B-design-system/design_system_proposal.md`. Then run the consistency gate when this accept is listed in `consistency.md`. When `design_system.previews_dirty` is true and at least one project module has `ui-preview/<id>/index.html` for an id that is not in `ui.skipped`, set `interactive.next_role: user_ds_preview_sync` and ask `mod_ds_preview_sync` in this same response. Do not ask `mod_ui_preview`, `mod_ui_review`, or `mod_layout_next` until that question is settled. When `previews_dirty` is false or no such folder exists, set `previews_dirty` to false and **continue after design-system accept** (below).

`defer`: set `Status: deferred` and `design_system.status` to `deferred`. Set `design_system.previews_dirty` to false and **reset `sync_plan` to empty**. Delete `B-design-system/design_system_proposal.md`. Do not ask the main layout and do not set `layout.status` to `deferred`. Ask `mod_module` in this same response.

`yes` or `no` with **Other**, when `review_rounds` is below 6: replace that one section, regenerate `theme.css` when Tokens or Components change, then **update design-system showcase pages only** (see below). Increment `design_system.review_rounds`. Leave `Status: open`. An **Other** that changes a stack row does not edit this file. Tell the user that change is `Adjust platform`.

**Showcase pages during a design-system edit** (`design_system.status` is still `open`). In the same turn as the section rewrite, update `catalog.html` and `C-main-layout/main-layout.html` when that file exists. Copy the current `B-design-system/theme.css` into each file (Tailwind: replace the `<style type="text/tailwindcss">` body; plain CSS: keep the relative `<link>`). Refresh `ds-meta` on `catalog.html` per the Preview section of `design-system.md`. A token-only edit stops there. When `ds-*` names or component structure changed, rewrite markup on those two files so each strictly follows the current design system. **Merge `design_system.sync_plan`** per **Design-system sync_plan** (below) on every review edit in this turn. On `main-layout.html`, keep menu labels and sample content. **Do not** edit any `ui-preview/<id>/` folder in this turn. When any module under `artifacts/03-modules/<Mxx>-*/` already has `ui-preview/<id>/index.html` for an id that is not in `ui.skipped`, set `design_system.previews_dirty` to true. Do not change `ui.delivered`, `ui.stale`, or `ui.skipped` on module jobs during edit-only turns. Ask `mod_design_system_review` again. Do not ask `mod_ds_preview_sync`, `mod_ui_preview`, or `mod_ui_review` until the user accepts the design system (`yes` with empty **Other**).

**Continue after design-system accept** (after `mod_ds_preview_sync` is settled, or when `previews_dirty` was false). Set `design_system.previews_dirty` to false. On the active module job, an id whose `ui-preview/<id>/index.html` exists, that is not in `ui.skipped` and not in `ui.delivered`, is preview-open. When any preview-open id remains, set `status: ui`, `interactive.next_role: user_ui_review`, and ask `mod_ui_review` in this same response. Ask `mod_ui_preview` only when a folder is still missing. Otherwise ask `mod_layout_next` when `layout.status` is `open`. When the layout is already `accepted` or `deferred`, ask `mod_module` when scope for this module is not resolved yet. When the job was `completed` or `tests` and every existing preview id is in `ui.delivered` or `ui.skipped`, leave that status. Another module whose preview is unsettled stays on disk until that module folder is resumed, then asks `mod_ui_review`.

`no` with empty **Other**: do not edit and do not increment `review_rounds`. Ask again.

When `review_rounds` is already 6: do not edit. The options are `yes`, `defer`, and `abort`.

`abort`: stop. Keep the file at `Status: open`.

`Design system: resume` sets `design_system.status` to `open`, sets `review_rounds` to 0, sets every section to `open`, and deletes `B-design-system/`. When the main layout was `accepted`, set `layout.status` to `open` and delete `C-main-layout/`. A `deferred` layout stays deferred. Existing `ui-preview/` files stay, but their ids are added to `ui.stale` and removed from `ui.delivered` on the next module job that touches them.

`Design system: revise` (when `design_system.status` is `accepted` and `B-design-system/` exists): set `design_system.status` and file `Status` to `open`. Do **not** delete `B-design-system/` or `ui-preview/`. Reset `design_system.review_rounds` to 0. Set `design_system.previews_dirty` to false and **reset `sync_plan` to empty** until the next review edit marks it again. Ask `mod_design_system_review` in this same response.

When `Adjust platform` runs and the design system was `accepted`, set it back to `open` after the new platform file is confirmed. A `deferred` design system stays deferred. When the main layout was `accepted`, set it back to `open` and delete `C-main-layout/`. A `deferred` layout stays deferred.


## Design-system flow preview sync (after accept)

Ask only when `design_system.status` is `accepted`, `design_system.previews_dirty` is true, and at least one module folder under `artifacts/03-modules/<Mxx>-*/` has `ui-preview/<id>/index.html` for an id that is not in `ui.skipped`. List every affected `{module} / {id}` above the form. One sentence says các folder feature vẫn đang bám design system **trước các lần sửa** cho đến khi bạn chọn cập nhật; trong lúc sửa DS chỉ `catalog.html` và `main-layout.html` được cập nhật.

Above the form, print **`sync_plan` summary** as `{summary}` (Vietnamese): which layers changed (token/CSS, đổi tên class, cấu trúc component, icon catalog, ds-meta). Say `sync_all` / `sync_some` apply **chỉ các lớp đó**; `sync_full` ép đồng bộ full markup (tier E).

## Design-system sync_plan (merge on each open review edit)

While `design_system.status` is `open`, each review edit that rewrites a section or `theme.css` **merges** into `index.yaml` `design_system.sync_plan`. Booleans OR across edits. Arrays append unique entries. `markup_dirty` is true when `class_renames`, `component_structure`, or `catalog_icons` is non-empty after the merge.

| Edit signal | Set on `sync_plan` | Notes |
|-------------|-------------------|--------|
| `tokens` section or `@theme` in `theme.css` | `tokens: true` | Tier A |
| Components: `@apply` / variables change, **same** `ds-*` names | `component_styles: true` | Tier A |
| Components: renamed `ds-*` class | append `{ from, to }` to `class_renames` | Tier B |
| Components: DOM pattern for a kit group changed in `catalog.html` | append group to `component_structure` (`dialog`, `table`, `button`, `form`, `input`, `toast`, `badge`, `pagination`, `logo`, `icon`, …) | Tier D |
| Icon SVG set or `.ds-icon` rules changed | `catalog_icons: true` | Tier C |
| `preview` section | `preview_meta: true` | Tier A refreshes `ds-meta` |

If `previews_dirty` is true but `sync_plan` is empty (all false, arrays empty), default to `tokens: true` and `component_styles: true` before sync.

**Question 1** — `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `mod_ds_preview_sync` | Design system đã chốt. Có {n} folder flow preview đang có thể lệch so với bản mới ({summary}). Muốn cập nhật preview feature theo design system mới không? | `sync_all` (Cập nhật tất cả — theo phân tích thay đổi), `sync_full` (Full markup tất cả — đồng bộ 100% như catalog), `sync_some` (Chọn feature), `skip` (Giữ nguyên HTML — đánh dấu cần review sau), `abort` (Dừng) |

`sync_all`: set `design_system.preview_sync_mode` to `targeted`. Set `design_system.preview_sync_selected` to every affected id grouped by module. Delegate **W** with a **design-system preview sync** for those ids (see **Sync flow previews** below). Then **continue after design-system preview sync** in this same response.

`sync_full`: same as `sync_all` but set `preview_sync_mode` to `full` (tier E on every selected HTML file).

`sync_some`: set `preview_sync_mode` to `targeted`. Ask question 2 in this same response.

`skip`: set `design_system.previews_dirty` to false, `design_system.markup_dirty` to false, and **reset `sync_plan` to empty**. On each affected `job.yaml`, for every listed id, remove that id from `ui.delivered` and add it to `ui.stale` if not already there. Leave `ui.skipped` unchanged. Do not call W. **Continue after design-system accept** in this same response. On the active module, open ids go to `mod_ui_review`, not `mod_ui_preview`.

`abort`: stop. Keep `design_system.previews_dirty` true and `interactive.next_role: user_ds_preview_sync`.

**Question 2** — only after `sync_some`. `allow_multiple: true`. Options are every affected id. `id` is the English feature id. The label is `{Mxx} / {id} — {4.1 name}`.

| id | prompt |
|----|--------|
| `mod_ds_preview_features` | Cập nhật preview cho những feature nào? Feature không chọn giữ nguyên HTML và được đánh dấu `ui.stale` như `skip`. |

Selected ids become `design_system.preview_sync_selected`. Unselected affected ids follow the `skip` job rules above. Then delegate W and **continue after design-system preview sync**.

**Sync flow previews** (only after `sync_all`, `sync_full`, or `sync_some`, never during an open design-system edit). The host passes `sync_plan`, `preview_sync_mode`, and `markup_dirty` on the **W** prompt. **W** updates every selected `ui-preview/**/*.html` under that module (the module hub, each `ui-preview/<id>/index.html`, and every screen file for selected ids), `B-design-system/catalog.html`, and `C-main-layout/main-layout.html` when that file exists.

| Tier | When | On feature preview HTML |
|------|------|-------------------------|
| **A** | `tokens`, `component_styles`, and/or `preview_meta` | Paste current `theme.css` into each page (Tailwind: `<style type="text/tailwindcss">`; plain CSS: `<link>`). Refresh `ds-meta` when `preview_meta` or after CSS paste. **Do not** change screens, fields, labels, or sample data. |
| **B** | `class_renames` non-empty | Apply each `{ from, to }` to `class` attributes on nodes that already use design-system markup. Do not regen whole files. |
| **C** | `catalog_icons: true` | Update reused `<svg class="ds-icon">` paths from `catalog.html` on pages that already show those icons. Keep surrounding copy and layout. |
| **D** | `component_structure` non-empty | Rewrite markup **only** inside subtrees that use the listed component groups (e.g. dialog chrome, table wrapper). Keep feature fields, table rows, and action labels from `feature.md`. |
| **E** | `preview_sync_mode: full`, or tier B–D cannot complete safely | Rewrite markup so the page strictly follows the current design system like `catalog.html`. Keep screens, fields, labels, step order, and sample data from each `feature.md`. |

Run tiers in order A → B → C → D on each file. Run tier E only when `preview_sync_mode` is `full` or a lower tier would leave invalid or mixed structure; say so in the W turn summary. Do not add a field or a branch. Do not add those ids to `tests.stale`.

**Continue after design-system preview sync**: set `design_system.previews_dirty` to false, `design_system.markup_dirty` to false, **reset `sync_plan` to empty**, clear `preview_sync_selected` and `preview_sync_mode`. Set `theme_synced_hash` to the sha256 of current `B-design-system/theme.css` when W synced at least one id. On each `job.yaml`, for every id W synced, remove that id from `ui.delivered` and from `ui.stale`. Then **continue after design-system accept**.


## Main layout

Skip when `layout.status` is `accepted` or `deferred`. Skip when `design_system.status` is not `accepted`. A deferred design system does not set `layout.status` to `deferred`. Show the section questions after `C-main-layout/main_layout_proposal.md` exists. If `C-main-layout/main-layout.md` has `Status: open` and every section is `pending`, skip the section questions and ask `mod_layout_review`.

The go-ahead is one question, `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `mod_layout_next` | Dựng main layout cho giao diện sau khi login thành công nhé? Đây là trang mock bối cảnh: sidebar, thanh trên, và vùng nội dung có dữ liệu mẫu. Dữ liệu mẫu không phải spec của feature. Màn hình trước login không nằm trong trang này. | `start` (Dựng main layout), `defer` (Để sau — không chặn design), `abort` (Dừng) |

`start` leads to the proposal on the next turn. `defer` sets `layout.status` to `deferred`, deletes `C-main-layout/main_layout_proposal.md` when that file exists, and asks `mod_module`. `abort` stops.

One question per section whose `status` is `open`. `allow_multiple: false`. Question ids: `mod_layout_regions`, `mod_layout_navigation`, `mod_layout_context`. Do not add a question per menu item.

| option `id` | label |
|-------------|-------|
| `recommended` | Giữ đề xuất |
| `alternative` | Phương án kia |
| `abort` | Dừng |

**Other** is the replacement text for that section. A rewrites only that section, at most 6 times.

When every section is `pending` and the review copy does not exist yet, the host writes `C-main-layout/main-layout.md` and `C-main-layout/main-layout.html`, keeps `C-main-layout/main_layout_proposal.md`, and leaves `layout.status` at `open`. Then ask the review question.

| id | prompt | options |
|----|--------|---------|
| `mod_layout_review` | Đã hài lòng với trang mock main layout chưa? Muốn sửa thì gõ vào Other và nêu tên mục (`regions`, `navigation`, hoặc `context`). | `yes` (Hài lòng, chốt), `no` (Chưa, cần sửa), `defer` (Để sau — không chặn design), `abort` (Dừng) |

`yes` with empty **Other**: set `Status: accepted` and `layout.status` to `accepted`. Delete `C-main-layout/main_layout_proposal.md`. Ask `mod_module` when scope for this module is not resolved yet. When the job was `completed` or `tests` and no preview was marked stale by a regions edit in this cycle, leave that status. When a regions edit marked ids `ui.stale`, set `status: ui` and ask `mod_ui_review`.

`defer`: set `Status: deferred` and `layout.status` to `deferred`. Delete `C-main-layout/main_layout_proposal.md`. Ask `mod_module` in this same response.

`yes` or `no` with **Other**, when `review_rounds` is below 6: replace that one section and update `main-layout.html`. Increment `layout.review_rounds`. Leave `Status: open`. A navigation-only edit does not mark `ui.stale`. A regions edit that changes the content area copies the sidebar and top bar into existing post-login previews and marks those ids `ui.stale`. An **Other** that changes a token or a `ds-*` class does not edit this file. Tell the user that change is `Design system: revise`. An **Other** that changes a stack row is `Adjust platform`.

`no` with empty **Other**: do not edit and do not increment `review_rounds`. Ask again.

When `review_rounds` is already 6: do not edit. The options are `yes`, `defer`, and `abort`.

`abort`: stop. Keep the file at `Status: open`.

`Layout: resume` sets `layout.status` to `open`, sets `review_rounds` to 0, sets every section to `open`, and deletes `C-main-layout/`. Existing post-login `ui-preview/` ids are added to `ui.stale` and removed from `ui.delivered`.

`Layout: revise` (when `layout.status` is `accepted` and `C-main-layout/` exists): set `layout.status` and file `Status` to `open`. Do **not** delete `C-main-layout/` or `ui-preview/`. Reset `layout.review_rounds` to 0. Ask `mod_layout_review` in this same response.

### Menu entry after a module is locked

Ask once, after Writer finishes that module's design finals and the consistency gate is `clear` or `stopped`, when `layout.status` is `accepted` and the module id is not already in `layout.nav_asked`. One question, `allow_multiple: false`. Ask it before `mod_ui_preview`.

| id | prompt | options |
|----|--------|---------|
| `mod_layout_nav_add` | Thêm module này vào menu của main layout nhé? Nhãn dùng tên module. Chỉ sửa trang mock, không vẽ lại flow preview. | `add` (Thêm vào menu), `skip` (Không thêm) |

`add`: append the module name to the Navigation section and to the menu in `main-layout.html`. Store `{ module, decision: added, label }` on `layout.nav_asked`. Do not mark `ui.stale`.

`skip`: store `{ module, decision: skipped, label: "" }` on `layout.nav_asked`. Do not edit the menu.

## Module inputs

Run `python tools/extract_inputs.py <inputs-dir>` before these questions. Paths and exit codes: [`artifact-layout.md`](artifact-layout.md), section Inputs.

Exit 2. One question, `allow_multiple: false`. The prompt lists every conflicting stem and the file names in it.

| id | prompt | options |
|----|--------|---------|
| `mod_inputs_conflict` | Trong `inputs/` có hai file trùng tên sau khi đổi sang snake_case, hoặc hai file cùng tên gốc. Sửa tên file rồi chạy lại. Dừng thiết kế? | `stop` (Dừng để sửa inputs/), `abort` (Dừng hẳn) |

`stop` and `abort` do not delete a file under `inputs/` and do not start A. `abort` sets `status: aborted`.

Exit 4. One question, `allow_multiple: false`. The prompt names each working `.md` the tool printed as `hand_edit`.

| id | prompt | options |
|----|--------|---------|
| `mod_inputs_hand_edit` | Bản .md trích từ inputs/ đã được sửa tay, file gốc không đổi. Giữ bản sửa hay trích lại? | `keep` (Giữ bản đã sửa), `regenerate` (Trích lại từ file gốc) |

Run the tool again on that directory with `--decide keep` or `--decide regenerate`. Then record `source.inputs`.

Exit 0, and a stored `working_sha256` differs, and a draft or a final already exists. One question, `allow_multiple: true`. Options are `keep` plus one option per current `in_scope` id (`id` is the feature id, label is the feature name).

| id | prompt | options |
|----|--------|---------|
| `mod_inputs_stale` | Tài liệu trong inputs/ đã đổi. Viết lại feature nào? | `keep` (Giữ thiết kế hiện tại), then one option per in-scope feature |

`keep` with no feature id stores the new hashes and does not rewrite. Any feature id rewrites those features and refreshes the module overview index. `keep` is ignored when a feature id is also selected. A feature that already has `test_scenarios.md` is added to `tests.stale`.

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

Do not propose a required platform row or a section of `A-foundation/api_contract.md`. Those are `P-infra`, `P-database`, `P-runtime`, `P-backend`, `P-api`, `P-auth`, and, unless deferred, `P-frontend`, `P-frontend-build`, and `P-frontend-style`. A login feature does not ask JWT or server session again. It may ask a parameter those rows left open, such as access lifetime, and only in the section that owns it.

A deferred feature adds no row. One recommended value and one rejected value per row. When nothing is open, the file is `Open: none` and the tables are omitted. The host then sets `choices.resolved: true`, sets `choices.for_features` to the current `in_scope` ids, and does not call AskQuestion.

When `Open` is a count, one `AskQuestion` call contains one question per row. `allow_multiple: false` on each. Question `id` is `mod_choice_` plus the row id in snake_case (`M-access-ttl` → `mod_choice_m_access_ttl`).

| option `id` | label |
|-------------|-------|
| `recommended` | Giữ đề xuất: {recommended} |
| `alternative` | Phương án kia: {rejected} |
| `undecided` | Để chưa chốt |

The prompt names the decision, the layer, and where it will be written. Module example: `Access token hết hạn sau bao lâu? Ghi một dòng ở module overview, mục 3.` Feature example: `Khóa đăng nhập sau bao nhiêu lần sai? Ghi ở feature login, mục 5.`

On answer, append one `choices.accepted` row (`id`, `layer`, `feature_id`, `decision`, `chosen`, `rejected`, `status`). `recommended` stores the recommended value with `status: accepted`. `alternative` stores the rejected value as `chosen`, and the recommended value as `rejected`, with `status: accepted`. `undecided` stores `chosen: chưa chốt` when `locale` is `vi` (`not decided` when `en`) and `status: undecided`. Then set `choices.resolved: true` and `choices.for_features` to the current `in_scope` ids. Next is the design turn.

The design turn writes each `accepted` row into the one layer above, with the rejected value kept. An `undecided` row stays in that same section and in the assumptions table. Every other file cites the ID and does not copy `chosen`. Cite each accepted platform ID. Omit a frontend ID when that row is deferred. When `A-foundation/api_contract.md` is accepted, cite it for the success envelope, the error envelope, shared codes, and pagination. Do not copy those shapes into the feature.

A later proposal, after a new `in_scope` feature, lists only new rows. It does not ask an ID already in `choices.accepted`.

To change a stack row, the user says `Adjust platform` instead of answering this form. The host sets `platform.ready` false, sets `platform.frontend` to `undecided`, sets all nine rows to `open`, deletes `A-foundation/platform_decisions.md`, clears `choices.accepted`, sets `choices.resolved` false, and returns to the platform proposal. An accepted contract returns to `open` after the new platform is accepted. A deferred contract stays deferred. Accepted conventions return to `open` after the new platform is accepted. Deferred conventions stay deferred.

## Review gate (after V, and after S when S ran)

### Tóm tắt (same message, before the form)

Emit `## Tóm tắt` in the job `locale` (default Vietnamese). Technical terms stay in English. This block is chat only. Do not write a file and do not paste a styled draft.

1. Module gate and the overview score.
2. One line per scored file: id, score, verdict.
3. Security verdict, or `Security: skipped`.
4. Each Critical or High finding in one line, or `Không có finding Critical hoặc High`.
5. Stored decisions by ID and home. Platform lines are every accepted required ID, plus any accepted integration ID (`P-id`, `P-time`), each with its chosen value so the user can react. When the contract is accepted, one line names `A-foundation/api_contract.md`. Module mục 3 and feature mục 5 lines show the ID, the home, and the chosen value. Do not add a second menu for a platform mechanism or for a contract section.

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


## Flow preview (after design finals, before test scenarios)

Skip this form when `design_system.status` is not `accepted`. A **draw candidate** is an in-scope feature that is not in `ui.skipped` and `ui-preview/<id>/index.html` is missing. A missing `ui` key means both lists are empty. An id in `ui.stale` with an existing folder is not a draw candidate; it is **preview-open** when it is also not in `ui.delivered`. Skip `mod_ui_preview` while `design_system.previews_dirty` is true; ask `mod_ds_preview_sync` first.

An id is preview-open when the design system is `accepted`, the folder exists, the id is not in `ui.skipped`, and the id is not in `ui.delivered`. When a draw candidate remains, ask `mod_ui_preview`. When no draw candidate remains and an id is preview-open, ask `mod_ui_review`. Do not ask the test question in either case. When no draw candidate remains and no id is preview-open, the preview gate is settled. Continue to test scenarios in the same response. When `design_system.status` is not `accepted`, this form is skipped and the preview gate is settled without HTML.

When design **W** just finished and a draw candidate remains, ask in that same response. Do not write HTML in that turn.

List the draw candidate ids and the 4.1 names above the form. One sentence says `feature.md` stays the spec. One sentence says Writer lập **dải kịch bản sử dụng** theo thứ tự phụ thuộc trong `feature.md`, rồi vẽ đủ màn cho từng bước design đã có (list, dialog tạo/sửa, confirm xóa, toast, lỗi inline, …). Dữ liệu mẫu nối từ bước trước sang bước sau. Bước design chưa có được ghi là lỗ và không có màn. Không sơ sài. A stale id is marked `design đã đổi` when `feature.md` changed, `design system đã đổi` when only the design system changed, or `main layout đã đổi` when a regions edit changed the content area. A navigation-only edit is not a preview candidate. One sentence says that when the main layout is accepted, a post-login page keeps the sidebar and top bar from `main-layout.html` and draws the feature only in the content area. Pre-login features (`auth`, `login`, `password`, or a feature whose screens are before login) do not use that sidebar.

**Question 1** — `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `mod_ui_preview` | Các feature sau đã chốt design và chưa có folder preview: {ids}. Vẽ giao diện luồng? | `draw` (Vẽ giao diện), `skip` (Bỏ qua — không nhắc lại các feature này), `abort` (Dừng) |

`draw` with one candidate: set `ui.selected` to that id, `ui.status` to `drafting`, and `interactive.next_role` to `ui_write`.

`draw` with more than one candidate: ask question 2 in this same response.

`skip`: append every current candidate to `ui.skipped` and continue to the test question.

`abort`: stop. Keep `status: ui` and `interactive.next_role: user_ui`.

**Question 2** — only after `draw` when more than one candidate remains. `allow_multiple: true`. Options are those candidates. `id` is the English feature id. The label is `{id} — {4.1 name}`.

| id | prompt |
|----|--------|
| `mod_ui_features` | Vẽ giao diện cho những feature nào? Feature không chọn được ghi là bỏ qua và không bị hỏi lại. |

Selected ids become `ui.selected`. Unselected candidates are appended to `ui.skipped`. An empty selection is `skip`. Then `interactive.next_role` is `ui_write`.

### Preview review

Ask after `ui-preview/<id>/index.html` exists for every id in `ui.selected`. The review covers the whole folder. One question, `allow_multiple: false`.

Before the form, name the repo-relative paths to `ui-preview/index.html` and each `ui-preview/<id>/index.html` in this review. Do not run `tools/serve_ui_preview.py` unless the user asks. The user opens those files in a browser; local HTTP is only needed to follow links between screens. Cursor's built-in HTML preview (`file+.vscode-resource.vscode-cdn.net`) returns not found for any other HTML file. Do not change the hrefs.

| id | prompt | options |
|----|--------|---------|
| `mod_ui_review` | Bản HTML đã khớp `feature.md` và bám đúng design system chưa (đúng thứ tự, đủ màn, dữ liệu mẫu nối, chỉ class `ds-*` hiện tại, không sơ sài)? | `yes` (Khớp feature và đúng design system), `redraw` (Sai thứ tự, thiếu màn, mẫu không nối, sơ sài, hoặc lệch design system), `flow` (Design thiếu bước hoặc luồng nghiệp vụ sai), `abort` (Dừng) |

`yes`: add the ids to `ui.delivered`, remove them from `ui.stale` and from `ui.selected`. Ask `mod_ui_preview` again when a draw candidate remains. A preview-open id asks `mod_ui_review` instead. Otherwise continue to test scenarios.

`yes` applies only when the folder matches `feature.md` and strictly follows the accepted design system. A page with an extra color, type size, spacing step, one-off class, second stylesheet, or an old component structure is not `yes`.

`redraw`, when `ui.review_rounds` is below 6: **Other** says what does not match (wrong step order, a missing screen, sample data that does not continue, a gap drawn as a screen, frames that are too sơ sài, or markup that diverges from the current design system), and names the feature id when more than one is selected. Rewrite that feature folder from `feature.md` and the current `design-system.md` and `theme.css`: the scenario strip on `index.html`, one file per screen, and states of a screen inside that file. Delete screen files the feature no longer names. Increment `ui.review_rounds`. Ask `mod_ui_review` again. Do not change `feature.md`. Do not add the id to `tests.stale`.

When `ui.review_rounds` is already 6: do not rewrite. The options are `yes`, `flow`, and `abort`. **Other** does not change the HTML.

`flow`: design feedback, including a gap step the user wants added to the feature. Return to A. Do not edit the business flow in the HTML and do not draw a screen for a step the design does not name. The next design **W** adds that id to `ui.stale`. When `test_scenarios.md` already exists, that same write adds the id to `tests.stale`. Do not ask the test question until the new `feature.md` is written and this preview is accepted again or skipped.

`abort`: stop. Leave `status: ui` and `interactive.next_role: user_ui_review`.

Every file in the folder strictly follows the accepted design system: current `ds-*` classes from `B-design-system/theme.css` and the current component structure only. When `P-frontend-style` names Tailwind, each file loads `@tailwindcss/browser` at that major and inlines `theme.css` in `<style type="text/tailwindcss">`. Otherwise it links `theme.css` as plain CSS. While the design system is `open`, only `catalog.html` and `main-layout.html` track the draft kit. After accept, **W** syncs feature previews only when the user chose `sync_all`, `sync_full`, or `sync_some` on `mod_ds_preview_sync`, using `sync_plan` tiers unless `sync_full` was chosen. Review does not score the HTML. `yes` still rejects a page that diverges from the design system.


## Test scenarios (last step, after the preview gate is settled)

Ask only when the preview gate is settled: `design_system.status` is not `accepted`, or every in-scope id is in `ui.skipped` or in `ui.delivered` and not in `ui.stale`. If `previews_dirty`, a draw candidate, or a preview-open id remains, ask that preview question instead.

A candidate is an in-scope feature whose preview is settled, that is not in `tests.skipped` and not in `tests.deferred`, and either `features/<id>/test_scenarios.md` is missing or the id is in `tests.stale`. A missing `tests` key means `deferred`, `skipped`, and `stale` are empty. An id whose preview is not settled stays off this form. An id in `tests.deferred` stays off this form until the user resumes this module folder or says `Tests: resume`. That resume removes the ids from `tests.deferred` and then applies this rule. When a test file already exists, a rewrite of `feature.md` adds the id to `tests.stale` and removes it from `tests.deferred` and from `tests.skipped`. A rewrite that does not add the id to `tests.stale` leaves `tests.deferred` unchanged.

Skip this form when there is no candidate. Set `status: completed` and `interactive.next_role: done`.

When the preview gate has just settled and a candidate remains, ask in that same response. Do not write a test draft in that turn. On resume of a `completed` job, ask only for settled ids that are still candidates. Resuming this module folder, or `Tests: resume`, clears `tests.deferred` first. A stop after `later`, and a different module, leave that list in place. If the design system is accepted and a preview is still open, ask the preview question instead. That question does not reopen the design.

List the candidate ids and the 4.1 names in the message above the form. One sentence says the design file stays as it is. A stale id is marked `design đã đổi`.

**Question 1** — `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `mod_test_scenarios` | Các feature sau đã chốt design và chưa có test case: {ids}. Viết `test_scenarios.md`? | `write` (Viết test case), `later` (Để sau — ghi nhận, hỏi lại khi resume module này), `abort` (Dừng) |

When every candidate is stale, the prompt is: `Design của các feature sau đã đổi: {ids}. Viết lại test_scenarios.md?` When the list mixes missing files and stale files, use both sentences.

`write` with one candidate: set `tests.selected` to that id, `tests.status` to `drafting`, and `interactive.next_role` to `test_draft`. The next turn writes the draft.

`write` with more than one candidate: ask question 2 in this same response.

`later`: append every current candidate to `tests.deferred`, set `tests.status` to `deferred`, set `status: completed`, and set `interactive.next_role` to `done`. Do not add the ids to `tests.skipped`. In the same reply, name the deferred ids and say the question returns when this module folder is resumed or the user says `Tests: resume`. Name one unfinished module. Do not ask this question again in this turn.

`abort`: stop. Keep `status: tests` and `interactive.next_role: user_tests`. Resume asks this question again. The ids are not deferred.

**Question 2** — only after `write` when more than one candidate remains. `allow_multiple: true`. Options are those candidates. `id` is the English feature id. The label is `{id} — {4.1 name}`.

| id | prompt |
|----|--------|
| `mod_test_features` | Viết test case cho những feature nào? Feature không chọn được ghi để sau và hỏi lại khi resume module này. |

Selected ids become `tests.selected` and are removed from `tests.deferred`. Unselected candidates are appended to `tests.deferred` and are not added to `tests.skipped`. An empty selection follows `later`. When at least one id is selected, `interactive.next_role` is `test_draft`.

### Test draft review

Ask after `test_scenarios_draft.md` exists for every id in `tests.selected`. One question, `allow_multiple: false`. The form always offers **Other**. **Other** is a revision note for one feature, and it names that feature id.

| id | prompt | options |
|----|--------|---------|
| `mod_test_review` | Đã hài lòng với bản nháp test case chưa? Muốn sửa thì gõ vào Other và nêu feature id. | `yes` (Hài lòng, viết file), `no` (Chưa, cần sửa), `abort` (Dừng) |

`yes` with empty **Other**: set `interactive.next_role` to `test_write`. The next turn writes `test_scenarios.md` for each selected id, deletes `test_scenarios_draft.md` unless the user said `Keep draft after final`, adds those ids to `tests.delivered`, and removes them from `tests.stale`, from `tests.deferred`, and from `tests.selected`. Ask `mod_test_scenarios` again when a candidate remains. Otherwise set `status: completed` and `interactive.next_role: done`.

`yes` or `no` with **Other**, when `tests.review_rounds` is below 6: rewrite only the named feature's draft. Increment `tests.review_rounds`. Leave `tests.status` at `review`. Ask `mod_test_review` again. An **Other** that names no selected id does not edit and does not increment the round. When only one feature is in `tests.selected`, a note without an id still revises that feature.

`no` with empty **Other**: do not edit and do not increment `tests.review_rounds`. Ask again.

When `tests.review_rounds` is already 6: do not edit. The options are `yes` and `abort`. **Other** does not change the draft.

`abort`: stop. Keep the drafts. Leave `status: tests` and `interactive.next_role: user_test_review`.

The draft uses `templates/test-scenarios-template.md` §B and §D without CSS. The styled file pastes `templates/document-style.md` §3 and drops the draft info table. Each scenario is one observable outcome in one sentence, one design operation per card, in mục 1 dependency order, classed as main flow, minor flow, or edge case. The source is that feature's `feature.md` only. Do not copy a label from the HTML when `feature.md` does not state it. A redraw that leaves `feature.md` unchanged does not mark the id stale. Review does not score either test file.

## Consistency (after an accepted change)

Rules: [`consistency.md`](consistency.md). Skip this form when the break list is empty, when `consistency.expected` is true, or when `consistency.round` is already 6. At round 6, list the remaining breaks and continue at `consistency.resume_next`.

List every break in the message, upper layer first. One sentence per layer names the files and the two values. Also name any module in `consistency.noted`. Noted modules are not questions.

Emit one question per layer that still has a break. `allow_multiple: false`. The question id is `mod_consistency_` plus the layer: `business`, `technical`, `platform`, `contract`, `conventions`, `design_system`, `layout`, `module`, `feature`, `ui`, `tests`.

| id | prompt | options |
|----|--------|---------|
| `mod_consistency_<layer>` | Lớp {layer} đang lệch với thay đổi vừa chốt: {files and the two values}. Sửa lớp này? | `now` (Sửa ngay), `later` (Để sau), `keep` (Giữ nguyên) |

Then one exit question. `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `mod_consistency_exit` | Tiếp tục với các lựa chọn trên, hay đầu ra đã đúng? | `continue` (Làm các mục vừa chọn), `expected` (Đầu ra đã đúng) |

`expected` sets `consistency.expected` true and `consistency.status` to `stopped`. Do not apply `now`. Continue at `consistency.resume_next`.

`continue` records `now`, `later`, and `keep` per [`consistency.md`](consistency.md), increments `consistency.round`, and applies the uppermost `now` layer. No `now` answer continues at `consistency.resume_next`.

## Legacy text replies (fallback)

Documented in [`interactive-mode.md`](interactive-mode.md#legacy-text-replies-fallback).
