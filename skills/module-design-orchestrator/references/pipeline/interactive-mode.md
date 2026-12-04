# Interactive mode (SSoT)

[`job-schema.md`](job-schema.md) | [`role-glossary.md`](role-glossary.md) | [`user-question-pack.md`](user-question-pack.md)

## Default

`execution_mode: interactive` is the **default**.

## Flow

```text
preconditions + hashes + inputs extract
  → [platform proposal → one question per open row → frontend? → review file → satisfied?]  # only when platform.ready is false
  → [ask: define API contract?]                                                 # skip when accepted or deferred
  → [contract proposal → one question per section → review file → satisfied or defer]
  → [ask: define coding convention?]                                            # skip when accepted or deferred
  → [convention proposal → one question per section → review file → satisfied or defer]
  → [ask: define UI design system?]                                             # skip when accepted or deferred
  → [design-system proposal → one question per section → review files → satisfied or defer]
  → [ask: draw post-login main layout?]                                     # only when the design system is accepted; skip when accepted, deferred, or the design system was deferred
  → [main-layout proposal → one question per section → review mock → satisfied or defer]
  → [user: module, with one recommendation]
  → [user: features + optional note]
  → ModuleDesignJob
  → [choice proposal → user answers]    # only when choices.resolved is false
  → A (drafts) → Checkpoint
  → V (review_report + per-file scores + module gate) → Checkpoint
  → [S when security.required and the gate would pass] → Checkpoint
  → [summary + user: approve / feedback] → Checkpoint
  → W (design finals) → Checkpoint
  → [ask: add this module to the main-layout menu?]                             # once, when the layout is accepted and this module is not in nav_asked
  → [user: flow preview, when the design system is accepted and a candidate remains]
  → W (ui-preview HTML) → Checkpoint
  → [user: preview matches the feature?]
  → [user: test scenarios, when the preview gate is settled and a candidate remains; later defers them until this module is resumed]
  → W (test_scenarios_draft.md) → Checkpoint
  → [user: accept the test draft]
  → W (test_scenarios.md) → Checkpoint [done]
```

After any accept in [`consistency.md`](consistency.md), before the next question:

```text
consistency scan
  → [user: one question per drifted layer, then continue or đầu ra đã đúng]
  → apply the uppermost sửa ngay through that layer's existing gate
  → scan again, at most 6 rounds
```

This skill is step 3 of 3. It starts only after business discovery and the technical overview are both `completed`. When **Next** is `done`, name one unfinished module and stop. Before that stop, a `completed` job whose preview is not settled moves to `user_ui` or `user_ui_review`. A settled preview with an in-scope feature that has no `test_scenarios.md` and is not in `tests.skipped` or `tests.deferred`, or an id in `tests.stale` that is not in `tests.deferred`, moves to `user_tests`. Ids in `tests.deferred` stay done until this module folder is resumed or the user says `Tests: resume`. Neither path reopens the design. Another module is a new job of this skill. Do not reopen an earlier stage unless the user asks to change the source or chooses sửa ngay on the consistency form.

Platform, the API contract, conventions, the design system, and the main layout are project gates. They update `index.yaml` and do not create a module folder. The module job is written after the user picks features. The main layout is asked only after the design system is accepted.

Design feedback returns to A, then V, then S when required, then the user again. That path resets `retry.architecture` to 0. It edits the row that owns the decision. It does not open the choices form again and does not copy the value into a second file.

Source feedback writes `upstream_change_request.md` and stops. It does not call A.

## Per-turn rules

Emit **at most one** primary deliverable per turn:

| Turn | Output |
|------|--------|
| Start | Preconditions, both hashes, `extract_inputs.py` when an `inputs/` directory exists, `index.yaml` |
| Platform proposal | `platform_proposal.md` only |
| Platform row answers | `index.yaml` row status. **Other** rewrites that section of `platform_proposal.md` only |
| Platform review copy | `platform_decisions.md` bullets. Keep `platform_proposal.md`. `ready` stays false |
| Platform review edit | That one bullet. Increment `platform.review_rounds` |
| Platform confirm | `platform.ready: true`. Delete `platform_proposal.md`. Then the consistency gate. If it does not ask, ask `mod_contract_next`, `mod_platform_next`, or `mod_module` |
| Contract go-ahead | No proposal in this turn. `start` leads to the contract proposal. `defer` records `deferred` and asks the convention question or `mod_module` |
| Contract proposal | `api_contract_proposal.md` only |
| Contract answers | `index.yaml`. **Other** rewrites that section of the proposal only |
| Contract review copy | `api_contract.md` with `Status: open`. Keep the proposal |
| Contract review edit | That one section. Increment `contract.review_rounds` |
| Contract confirm | `Status: accepted` or `deferred`. Delete `api_contract_proposal.md`. Then the consistency gate. If it does not ask, ask `mod_platform_next` or `mod_module` |
| Convention go-ahead | No file. `start` leads to the convention proposal. `defer` records `deferred` and asks `mod_module` |
| Convention proposal | `coding_convention_proposal.md` only |
| Convention answers | `index.yaml`. **Other** rewrites that section of the proposal only |
| Convention review copy | `coding_conventions.md` with `Status: open`. Keep the proposal |
| Convention review edit | That one section. Increment `conventions.review_rounds` |
| Convention confirm | `Status: accepted` or `deferred`. Delete `coding_convention_proposal.md`. Then the consistency gate. If it does not ask, ask the design-system question when that gate is open, otherwise `mod_module` |
| Design-system go-ahead | No file. `start` leads to the proposal. `defer` records `deferred` and asks `mod_module` |
| Design-system proposal | `design_system_proposal.md` only |
| Design-system answers | `index.yaml`. **Other** rewrites that section of the proposal only |
| Design-system review copy | `B-design-system/design-system.md`, `theme.css`, and `catalog.html`. Keep the proposal |
| Design-system review edit | That section and `theme.css` when needed; update `catalog.html` and `main-layout.html` only (theme copy always; markup when component structure changed). Merge `design_system.sync_plan` per `user-question-pack.md`. Set `design_system.previews_dirty` when any non-skipped feature preview folder exists. Do not edit feature `ui-preview/` until accept. Increment `design_system.review_rounds` |
| Design-system confirm | `Status: accepted` or `deferred`. Delete `design_system_proposal.md`. Then the consistency gate. If it does not ask and `previews_dirty` is true with existing preview folders, ask `mod_ds_preview_sync`. Otherwise **continue after design-system accept** per `user-question-pack.md`. A deferred design system skips the layout and asks `mod_module` |
| Main-layout go-ahead | No file. `start` leads to the proposal. `defer` records `deferred` and asks `mod_module`. Not asked when the design system is deferred |
| Main-layout proposal | `main_layout_proposal.md` only |
| Main-layout answers | `index.yaml`. **Other** rewrites that section of the proposal only |
| Main-layout review copy | `C-main-layout/main-layout.md` and `main-layout.html`. Keep the proposal |
| Main-layout review edit | That section and `main-layout.html`. A navigation-only edit does not mark `ui.stale`. A regions edit that changes the content area resyncs the sidebar and top bar into post-login previews and marks those ids `ui.stale`. Increment `layout.review_rounds` |
| Main-layout confirm | `Status: accepted` or `deferred`. Delete `main_layout_proposal.md`. Then the consistency gate. If it does not ask, ask `mod_module` |
| Module menu | After design finals, once per module when the layout is accepted. **Add** updates the mock menu only |
| Preview files | `ui-preview/index.html` and `ui-preview/<id>/` + `## Checkpoint` |
| Preview review | `yes` delivers those ids. A mismatch rewrites the HTML from `feature.md`. A wrong business flow returns to A |
| Scope | Module recommendation, then the feature breakdown, then AskQuestion, then `job.yaml`, `index.yaml`, `## ModuleDesignJob`, `## Checkpoint` |
| Choice proposal | `choice_proposal.md` only |
| Choices answered | `job.yaml` `choices.*` + `## Checkpoint` |
| A | drafts + sync `job.yaml` + `## Checkpoint` |
| V | `review_report.md` + sync `job.yaml` (`review.*`) + `## Checkpoint` |
| S | sync `job.yaml` `security.verdict` + `## Checkpoint`. No file |
| User approve / feedback | Update `user_gate` + `## Checkpoint` |
| W | design finals + remove design drafts (unless keep) + `## Checkpoint`, then the consistency gate. Preview and test questions wait until that gate is `clear` or `stopped` |
| Test draft | `features/<id>/test_scenarios_draft.md` for each selected id + `## Checkpoint` |
| Test file | `features/<id>/test_scenarios.md`, remove those test drafts (unless keep) + `## Checkpoint`. `status: completed` when no candidate remains. Do not scan consistency from this turn |
| Consistency | No design file. Break list, then `mod_consistency_<layer>` and `mod_consistency_exit` when a break remains and `round` is below 6 |

Agents read files from disk. The host passes paths, both source hashes, every `source.inputs` working path, the feature scope, and the latest feedback. It does not paste a styled final.

## User input: AskQuestion (mandatory in Cursor)

Do **not** stop at checkpoint text alone. Call Cursor **`AskQuestion`** per [`user-question-pack.md`](user-question-pack.md). Prompts and option labels are Vietnamese. Technical terms stay in English. Option `id`s stay English.

- Before any write: project conflict if needed
- When platform is open: one question per open row, the frontend question while that group is undecided, then the review question on `platform_decisions.md`, then the API-contract question
- When the contract is open: one question per open section, then the review question on `api_contract.md`, then the coding-convention question
- When conventions are open: one question per open section, then the review question on `coding_conventions.md`, then the design-system question
- When the design system is open: one question per open section, then the review question on `B-design-system/design-system.md`, then the main-layout question when that accept left `layout.status` open
- When the design system is accepted and the main layout is open: one question per open section, then the review question on `C-main-layout/main-layout.html`
- Before the job file: one recommended module, then the feature breakdown, then scope. Do not mark scope resolved from a host guess
- When `choices.resolved` is false and the proposal has one or more rows: one question per open row. `Open: none` does not call AskQuestion
- After V (and after S when S ran): `## Tóm tắt`, then approve / feedback class / override / abort
- After an accept listed in `consistency.md`: the consistency form when a break remains. Preview and test questions wait until that gate is `clear` or `stopped`
- After design finals, when the consistency gate is `clear` or `stopped` and the main layout is accepted and this module is not in `layout.nav_asked`: `mod_layout_nav_add`. Then, when `previews_dirty` is true ask `mod_ds_preview_sync`; when the design system is accepted and a draw candidate remains: `mod_ui_preview`, then the HTML, then `mod_ui_review`. A folder that exists but is not in `ui.delivered` stays on `mod_ui_review`. Then, when the preview gate is settled and a test candidate remains: `mod_test_scenarios`, then the test draft, then `mod_test_review`. Do not ask tests while a preview candidate or an unaccepted folder remains

Still emit `## Checkpoint` so job state is visible in the transcript.

## Checkpoint block (mandatory)

```markdown
## Checkpoint

**Mode**: interactive
**Job**: `<job_id>` or `(none)` before a module is chosen
**Module**: `<Mxx> <slug>` or `(none)`
**Completed**: platform | contract | conventions | design_system | layout | scope | A | V | S | ...
**Next**: platform | user_platform | user_platform_review | user_contract_next | contract | user_contract | user_contract_review | user_platform_next | conventions | user_conventions | user_conventions_review | user_design_system_next | design_system | user_design_system | user_design_system_review | user_ds_preview_sync | user_layout_next | layout | user_layout | user_layout_review | user_layout_nav | user_scope | user_choices | A | V | S | user_review | W | user_ui | ui_write | user_ui_review | user_tests | test_draft | user_test_review | test_write | user_consistency | done | blocked_on_source
**Scope**: <in_scope ids> · deferred <ids> · note `<scope.note or none>`
**Platform**: ready | open
**Contract**: accepted | deferred | open
**Conventions**: accepted | deferred | open
**Design system**: accepted | deferred | open
**Layout**: accepted | deferred | open
**Choices**: resolved | open
**UI**: open | drafting | review | skipped | completed | (none before design W, or while the design system is deferred)
**Tests**: open | drafting | review | skipped | completed | (none before the preview step finishes)
**Source hashes**: business `<sha256>` · technical `<sha256>` · inputs `<count of source.inputs>`
**Stale**: yes `<feature ids>` | no
**Review**: module `<n>` / 100 — gate `<PASS|FAIL|N/A>`
**Security**: `<verdict or skipped>`
**Producer retry**: `<retry.architecture>` / 2
**Awaiting**: ask_question | proceed

**User UI**: AskQuestion form (see user-question-pack.md)

**Disk**: Updated: `artifacts/03-modules/index.yaml`. After the module job exists, also `artifacts/03-modules/<Mxx>-<slug>/job.yaml`
```

## Bước tiếp theo (mandatory, after every checkpoint)

Emit this heading in the same user-visible message, after the checkpoint. Write it in the job `locale` (default Vietnamese). Technical terms stay in English: module, feature, draft, overview, gate, Resume.

Do not stop at `Next: A`. Say what that step produces, then say how the user starts it. One next step only.

When **Awaiting** is `ask_question`, the form is the next step. Tell the user to choose on the form. Do not also ask them to type a command.

When **Awaiting** is `proceed`, the host does not start the next role in this turn. Before a module job exists, `Output dir` is `artifacts/03-modules` and the last line is `Resume from index.yaml.` After the job exists, give this message, with `Output dir` filled from the job:

```text
@module-design-orchestrator
Use module-design-orchestrator.
Output dir: artifacts/03-modules/<Mxx>-<slug>
Resume from job.yaml.
```

| Next | Tell the user |
|------|----------------|
| `platform` | Architecture viết `platform_proposal.md` (Infra, Backend, Frontend). Gửi khối Resume với `Output dir: artifacts/03-modules`. |
| `user_platform` | Mỗi dòng còn mở: giữ đề xuất, phương án kia, hoặc Other với một giá trị. Khi frontend chưa chốt, form hỏi project có giao diện không. Khi mọi dòng bắt buộc đã có giá trị hoặc được bỏ qua, file `platform_decisions.md` được ghi và form hỏi đã hài lòng chưa. |
| `user_platform_review` | Đọc `platform_decisions.md`. Chọn Hài lòng, Chưa, hoặc Dừng. Muốn sửa thì gõ vào Other, ví dụ `P-database: PostgreSQL 17`. |
| `user_contract_next` | Chọn Làm API contract, Để sau, hoặc Dừng. |
| `contract` | Architecture viết `api_contract_proposal.md` (success, error, codes, pagination) theo `P-api` đã chốt. Gửi khối Resume với `Output dir: artifacts/03-modules`. |
| `user_contract` | Mỗi mục còn mở: giữ đề xuất, phương án kia, hoặc Other. Khi đủ mục, file `api_contract.md` được ghi và form hỏi đã hài lòng chưa. |
| `user_contract_review` | Đọc `api_contract.md`. Chọn Hài lòng, Chưa, Để sau, hoặc Dừng. Muốn sửa thì gõ vào Other và nêu tên mục. |
| `user_platform_next` | Chọn Làm coding convention, Để sau, hoặc Dừng. |
| `conventions` | Architecture viết `coding_convention_proposal.md` theo platform đã chốt. Gửi khối Resume với `Output dir: artifacts/03-modules`. |
| `user_conventions` | Mỗi mục còn mở: giữ đề xuất, phương án kia, hoặc Other. Khi đủ mục, file `coding_conventions.md` được ghi và form hỏi đã hài lòng chưa. |
| `user_conventions_review` | Đọc `coding_conventions.md`. Chọn Hài lòng, Chưa, Để sau, hoặc Dừng. Muốn sửa thì gõ vào Other và nêu tên mục. |
| `user_design_system_next` | Chọn Làm design system, Để sau, hoặc Dừng. |
| `design_system` | Architecture viết `design_system_proposal.md` theo `P-frontend-style` đã chốt. Gửi khối Resume với `Output dir: artifacts/03-modules`. |
| `user_design_system` | Mỗi mục còn mở: giữ đề xuất, phương án kia, hoặc Other. Khi đủ mục, `B-design-system/` được ghi và form hỏi đã hài lòng chưa. |
| `user_design_system_review` | Đọc `B-design-system/design-system.md` và `catalog.html`. Chọn Hài lòng, Chưa, Để sau, hoặc Dừng. Muốn sửa thì gõ vào Other và nêu tên mục. |
| `user_layout_next` | Chọn Dựng main layout, Để sau, hoặc Dừng. Chỉ khi design system đã chốt. |
| `layout` | Architecture viết `main_layout_proposal.md` (regions, navigation, context). Gửi khối Resume với `Output dir: artifacts/03-modules`. |
| `user_layout` | Mỗi mục còn mở: giữ đề xuất, phương án kia, hoặc Other. Khi đủ mục, `C-main-layout/` được ghi và form hỏi đã hài lòng chưa. |
| `user_layout_review` | Mở `C-main-layout/main-layout.html`. Chọn Hài lòng, Chưa, Để sau, hoặc Dừng. Muốn sửa thì gõ vào Other và nêu tên mục (`regions`, `navigation`, hoặc `context`). |
| `user_layout_nav` | Chọn Thêm vào menu hoặc Không thêm. Chỉ sửa trang mock. |
| `user_scope` | Đọc module được đề xuất, rồi chọn trên form. Feature không chọn là deferred. Ghi chú nằm ở câu hỏi riêng và không đổi danh sách feature. |
| `user_choices` | Đọc từng dòng còn mở. Chọn đề xuất, phương án kia, hoặc Để chưa chốt. Không hỏi lại stack đã chốt hoặc API contract. |
| `A` | Architecture viết `module_overview_draft.md` và `feature_draft.md` cho từng feature in_scope. Gửi khối Resume ở trên. |
| `V` | Review chấm từng draft và module gate. Gửi khối Resume ở trên. |
| `S` | Security rà soát các feature identity và access. Gửi khối Resume ở trên. |
| `user_review` | Đọc `## Tóm tắt`, rồi chọn trên form: Duyệt và viết design, Góp ý design, Đổi technical overview, Đổi business overview, hoặc Dừng. |
| `W` | Writer ghi `module_overview.md` và `features/<id>/feature.md`. Gửi khối Resume ở trên. **Host không kết thúc turn sau W.** Chạy cổng consistency trước. Chỉ khi cổng đó `clear` hoặc `stopped`: nếu main layout `accepted` và module chưa có trong `nav_asked` thì hỏi `mod_layout_nav_add`; nếu `previews_dirty` thì hỏi `mod_ds_preview_sync`; nếu design system `accepted` và còn draw candidate thì hỏi `mod_ui_preview`; nếu HTML đã có nhưng chưa `yes` thì hỏi `mod_ui_review`; chỉ khi preview đã settled thì hỏi test khi còn candidate. |
| `user_ui` | Chọn Vẽ giao diện luồng, Bỏ qua, hoặc Dừng. Nhiều feature thì chọn id trên form kế tiếp. |
| `ui_write` | Writer ghi `ui-preview/index.html` và folder `ui-preview/<id>/`. Tên folder là id feature. `index.html` trong folder là **dải kịch bản** (`ds-steps`) theo thứ tự phụ thuộc trong `feature.md`, mỗi bước có màn thì link sang file của màn đó. Mỗi màn một file HTML, tên kebab-case ngắn (`sign-in.html`, `roles.html`). Empty, validation, toast, confirm của cùng một màn nằm trong file đó, không tách file theo trạng thái. Dữ liệu mẫu nối giữa các file. Bước design chưa có là lỗ, không có file. Vẽ lại thì thay cả folder và xóa file màn mà feature không còn đặt tên. Sau `ds-banner` có `ds-meta`. Khi main layout đã chốt, mọi file sau login giữ sidebar và thanh trên của `main-layout.html`. Màn trước login không gắn sidebar đó. Trang bám đúng design system hiện tại: chỉ class `ds-*` đang có trong `theme.css`. Dialog dùng header, body, footer. Bảng dùng padding của `ds-table`. Không đặt margin riêng trên field. Tailwind thì nhúng `theme.css` vào từng file. |
| `user_ui_review` | Mở hub `ui-preview/` (đường dẫn repo). Agent không tự chạy Python server; cần bấm link giữa các màn thì tự bật HTTP (Live Server, `tools/serve_ui_preview.py`, …). Preview trong Cursor báo not found khi bấm sang file HTML khác. Chọn Khớp, Sai thứ tự hoặc thiếu màn, Design thiếu bước hoặc luồng sai, hoặc Dừng. Luồng sai hoặc bước còn thiếu quay về Architecture và sửa `feature.md`. |
| `user_tests` | Chọn Viết test case, Để sau, hoặc Dừng. Nhiều feature thì chọn id trên form kế tiếp. Feature không chọn được ghi để sau. |
| `test_draft` | Writer ghi `features/<id>/test_scenarios_draft.md` từ `feature.md` đã chốt. Mỗi thẻ là một kết quả quan sát được, một operation, xếp main flow, minor flow, hoặc edge case, theo thứ tự phụ thuộc mục 1. Chưa gắn CSS. Gửi khối Resume ở trên. |
| `user_test_review` | Đọc bản nháp. Chọn Hài lòng, Chưa, hoặc Dừng. Muốn sửa thì gõ vào Other và nêu feature id. |
| `test_write` | Writer ghi `features/<id>/test_scenarios.md` và xóa bản nháp. Gửi khối Resume ở trên khi còn candidate. |
| `user_consistency` | Đọc các lớp đang lệch. Mỗi lớp chọn Sửa ngay, Để sau, hoặc Giữ nguyên, rồi chọn Làm các mục vừa chọn hoặc Đầu ra đã đúng. |
| `done` | Job này xong. Nêu một module chưa `completed`. Module đó là job mới: `@module-design-orchestrator` và mã module, ví dụ M02. |
| `blocked_on_source` | Sửa file nguồn nêu trong `upstream_change_request.md`, rồi gửi khối Resume ở trên. |

### Legacy text replies (fallback)

Only if `AskQuestion` cannot run:

- `Scope: M01 features: auth, permission` — resolve scope. Ids are the English file names
- `Accept platform` — write `platform_decisions.md` as bullets from the pending rows and set `platform.ready` true
- `Accept contract` — set `api_contract.md` to `Status: accepted`
- `Defer contract` — set `contract.status` to `deferred` and continue to the convention question
- `Contract: resume` — set `contract.status` to `open` and return to the contract proposal
- `Accept conventions` — set `coding_conventions.md` to `Status: accepted`
- `Defer conventions` — set `conventions.status` to `deferred` and continue to the design-system question
- `Conventions: resume` — set `conventions.status` to `open` and return to the convention proposal
- `Accept design system` — set `B-design-system/design-system.md` to `Status: accepted`
- `Defer design system` — set `design_system.status` to `deferred`, do not ask the main layout, and continue to scope
- `Sync previews` — when `design_system.status` is `accepted` and `previews_dirty` is true, same as `sync_all` on `mod_ds_preview_sync`
- `Sync previews: full` — same as `sync_full` on `mod_ds_preview_sync`
- `Sync previews: auth, roles` — same as `sync_some` with those ids
- `Design system: resume` — set `design_system.status` to `open`, delete `B-design-system/`, and return to the proposal. Add existing preview ids to `ui.stale` on the module job when one exists. Set `design_system.previews_dirty` to true when those folders exist
- `Design system: revise` — set `design_system.status` and file `Status` to `open`, keep `B-design-system/` and `ui-preview/`, reset `design_system.review_rounds` to 0, set `design_system.previews_dirty` to false, and ask `mod_design_system_review`. After `yes`, when `design_system.previews_dirty` is true, ask `mod_ds_preview_sync` (same turn)
- `Accept main layout` — set `C-main-layout/main-layout.md` to `Status: accepted`
- `Defer main layout` — set `layout.status` to `deferred` and continue to scope. Does not apply when the design system is deferred; that path never asks this gate
- `Layout: resume` — set `layout.status` to `open`, delete `C-main-layout/`, and return to the proposal. Add existing post-login preview ids to `ui.stale`
- `Layout: revise` — set `layout.status` and file `Status` to `open`, keep `C-main-layout/` and `ui-preview/`, reset `layout.review_rounds` to 0, and ask `mod_layout_review`
- `Draw preview` — select every current preview candidate and continue at `ui_write`
- `Draw preview: auth, permission` — select those ids. Any other current candidate is skipped
- `Skip preview` — append the current candidates to `ui.skipped`. That settles those ids. Continue to the test question when no preview-open id remains
- `Accept preview` — add the open ids to `ui.delivered`. When no preview candidate and no preview-open id remains, continue to the test question
- `Redraw preview: auth` — the picture does not match `feature.md`. Rewrite that HTML only. Do not add the id to `tests.stale`
- `Revise flow: auth` — the business flow is wrong. Return to A. Do not treat the HTML as the spec. The next design W adds the id to `ui.stale` and, when `test_scenarios.md` exists, to `tests.stale`. Do not ask the test question until the new preview is settled
- `Accept recommended choices` — copy every choice-proposal row as recommended
- `Adjust platform` — set `platform.ready` false, set `platform.review_rounds` to 0, set `platform.frontend` to `undecided`, set all nine rows to `open`, delete `platform_decisions.md`, clear `choices.accepted`, set `choices.resolved` false, and return to the platform proposal. Use this to change infra, database, runtime, backend framework, API style, auth mechanism, or a frontend row. When the contract was `accepted`, set it to `open` after the new platform file is confirmed. A `deferred` contract stays deferred. When conventions were `accepted`, set them to `open`. A `deferred` convention stays deferred. When the design system was `accepted`, set it to `open` and delete `B-design-system/` after the new platform file is confirmed. A `deferred` design system stays deferred. When the main layout was `accepted`, set it to `open` and delete `C-main-layout/` after the new platform file is confirmed. A `deferred` layout stays deferred
- `Approve writer` — gate OK and proceed to W
- `Revise design: <feedback>` — retry A (does not increment `retry.architecture`)
- `Revise technical overview: <feedback>` — write the upstream request and stop
- `Revise business overview: <feedback>` — write the upstream request and stop
- `Proceed anyway` — set `override_threshold: true` and go to W
- `Abort` — stop; preserve the job
- `Write tests` — select every current test candidate and continue at the test draft
- `Write tests: auth, permission` — select those ids. Append every other current candidate to `tests.deferred`. Do not add those ids to `tests.skipped`
- `Defer tests` — append the current candidates to `tests.deferred`, set `tests.status` to `deferred`, set `status: completed`, and set `interactive.next_role` to `done`. Name those ids, say resume with this module's Output dir or `Tests: resume`, and name one unfinished module. Do not add the ids to `tests.skipped`
- `Skip tests` — same as `Defer tests`
- `Tests: resume` — on this module job, remove every id from `tests.deferred`. When the preview gate is settled and a candidate remains, set `status: tests` and ask `mod_test_scenarios`. When the preview is still open, ask that preview question first
- `Accept test draft` — accept the open test draft and continue at the test file
- `Resume consistency` — set `consistency.round` to 0 and ask the consistency form again
- `Consistency: expected` — set `consistency.expected` true, do not apply queued updates, and continue at `consistency.resume_next`

## Choices

When `platform.ready` is true, the contract, conventions, and the design system are `accepted` or `deferred`, the main layout is `accepted` or `deferred` or the design system is `deferred`, scope is resolved, and `choices.resolved` is false, the next A turn writes `choice_proposal.md` only. Questions and where each answer is stored: [`user-question-pack.md`](user-question-pack.md).

`Open: none` sets `choices.resolved: true` and `choices.for_features` to the current `in_scope` ids. No form. Next is the design turn.

Adding an `in_scope` feature that is missing from `choices.for_features` sets `choices.resolved` false. The next proposal lists only the new rows. Rows already in `choices.accepted` stay and are not asked again.

`Adjust platform` clears `choices.accepted`, sets `choices.resolved` false, sets `platform.frontend` to `undecided`, deletes `platform_decisions.md`, and returns to the platform proposal. An accepted contract returns to `open` after the new platform file is confirmed. A deferred contract stays deferred. Accepted conventions return to `open` after the new platform file is confirmed. Deferred conventions stay deferred.

## Platform rows

When `platform.ready` is false and the review copy is not already waiting, A writes `A-foundation/platform_proposal.md` only. The proposal has a section for each `open` row, grouped Infra, Backend, then Frontend. The Frontend group is included while `platform.frontend` is `undecided` or `yes`, and omitted when it is `deferred`. Questions, **Other**, and the three-rewrite cap: [`user-question-pack.md`](user-question-pack.md). Rounds live on `index.yaml`, per row. Picking the recommendation or the other option does not increment the round. **Other** does.

A fourth **Other** on the same row does not call A. Stop, summarize the open rows, and offer the current recommendation or abort.

When no required row is `open` and at least one row is `pending`, the host writes the bullet file, keeps `platform_proposal.md`, and asks `mod_platform_review`. Rows already `accepted` stay in the file. File edits do not call A. `platform.review_rounds` caps those edits at 6. Confirming the file deletes `platform_proposal.md` and asks `mod_contract_next` when the contract is still `open`.

## API contract

When `platform.ready` is true, the user chose `start`, and `contract.status` is `open`, the next A turn writes `A-foundation/api_contract_proposal.md` only. With no further description the recommended body is `error`, `data`, `message`, and `detail`: success has `error` null and `message` `success`, and a failure uses `auth_001` or `common_001` instead of a descriptive code. The host then writes `A-foundation/api_contract.md` for review, keeps the proposal, and asks `mod_contract_review`. Confirm sets `accepted`. Defer sets `deferred`. Either one deletes `api_contract_proposal.md`. Either one asks the coding-convention question when conventions are still `open`, and otherwise asks the module question. Review does not score either file. The design turn cites an accepted contract and does not invent a second envelope.

## Conventions

When `platform.ready` is true, the contract is `accepted` or `deferred`, the user chose `start`, and `conventions.status` is `open`, the next A turn writes `A-foundation/coding_convention_proposal.md` only. The host then writes `A-foundation/coding_conventions.md` for review, keeps the proposal, and asks `mod_conventions_review`. Confirm sets `accepted`. Defer sets `deferred`. Either one deletes `coding_convention_proposal.md`. Either one asks the module question next. Review does not score either file. The design turn does not copy conventions into a feature.


## Design system

When `platform.ready` is true, the contract and conventions are `accepted` or `deferred`, the user chose `start`, and `design_system.status` is `open`, the next A turn writes `B-design-system/design_system_proposal.md` only. Sections are Tokens, Components, and Preview. The proposal follows `P-frontend-style` and does not choose a stack row. Tailwind uses that major's `@theme` and `ds-*` classes. Any other style, including a deferred frontend, uses the same `ds-*` names as plain CSS. The host writes `B-design-system/` when every section is `pending` and keeps `design_system_proposal.md` until accept or defer, which deletes it. Components follow the minimum kit in `job-schema.md` (logo, type scale, button sizes, dialog header/body/footer, toast, table cell padding, four spacing steps). `catalog.html` renders every variant. There is still one question for Components, not one question per part.

## Main layout

When the design system is `accepted`, the user chose `start`, and `layout.status` is `open`, the next A turn writes `C-main-layout/main_layout_proposal.md` only. Sections are Regions, Navigation, and Context. The host writes `C-main-layout/main-layout.md` and `C-main-layout/main-layout.html`. The HTML is the page the user reviews: sidebar, top bar, and sample content in the main area. Sample content is not a feature spec. Pre-login screens are not on the page. Markup uses `ds-*` only. A missing class goes back to the design system. Confirm sets `accepted` and deletes `main_layout_proposal.md`. Defer sets `deferred`, deletes `main_layout_proposal.md`, and does not block module design. A deferred design system never asks this step. Review does not score these files.

After Writer finishes a module and the layout is `accepted`, ask once whether to add that module's name to the menu. That edit updates the mock only.

## Flow preview

When design finals exist, the design system is `accepted`, and a draw candidate remains (after `previews_dirty` is false), ask before test scenarios. The test question stays closed until the preview gate is settled: the design system is not `accepted`, or every in-scope id is in `ui.skipped` or in `ui.delivered` and not in `ui.stale`. A folder that exists but is not yet accepted is `mod_ui_review`, not the test question. `redraw` does not add the id to `tests.stale`. W writes the folder `ui-preview/<id>/` from that feature's `feature.md`. `index.html` starts with a usage-scenario strip in dependency order and links to one file per screen. Each screen file is **screen-complete** for that step (list, create, edit, delete confirm, detail, empty, validation, toast or banner — concrete fields and copy, sample data continuing across files). States of one screen stay in that file. A step the design does not name is a gap and has no file. Every file uses `ds-*` only, including dialog header, body, and footer, and the table cell padding from the kit. When the main layout is accepted, every post-login file copies its sidebar and top bar and draws the feature in the content area. Pre-login files do not. A Tailwind style inlines `theme.css` into every file and loads `@tailwindcss/browser` at the locked major. The HTML is not a second spec. Before `mod_ui_review`, the host names the hub paths only and does not run a preview server unless the user asks. The user opens those files in a browser; local HTTP is only needed to follow links between screens. Cursor's built-in HTML preview returns not found for a link to another HTML file. Href values stay relative.

While the design system is `open`, an edit updates `catalog.html` and `main-layout.html` only and sets `design_system.previews_dirty` when feature preview folders exist. Feature `ui-preview/` folders are not edited until the user accepts the design system and chooses `sync_all`, `sync_full`, or `sync_some` on `mod_ds_preview_sync`. **W** then syncs the selected previews plus `catalog.html` and `main-layout.html` using `sync_plan` tiers A–E (`preview_sync_mode: full` forces tier E). `skip` marks ids `ui.stale` without rewriting HTML. The sync does not add `tests.stale`. After sync is settled, ask `mod_ui_review` for preview-open ids on the active module. Ask `mod_ui_preview` only when a folder is still missing. `yes` requires a match to `feature.md` and to the design system.

## Consistency

The scan, the form, the six-round cap, and how sửa ngay reopens a layer: [`consistency.md`](consistency.md). One queued layer per turn. Another module is a handoff, not a draft in this turn.

## Retry

- Max **2** consecutive FAIL results that send work back to A (`retry.max_per_role`)
- A review FAIL and a security FAIL both increment `retry.architecture`
- Pass `review_report.md` **Re-review Criteria**, and security findings when those caused the retry, verbatim
- Design feedback sets `retry.architecture` back to 0, then A → V → S if required → user
- After 2 FAILs: stop, summarize, and AskQuestion with the Vietnamese `proceed_anyway` and `abort` labels from the review gate. Do not call A again until the user chooses

## Stale source

Run `extract_inputs.py` before this comparison. Exit 2, 3, or 4 follows Inputs in `artifact-layout.md` and does not start A.

When `source.business_hash` or `source.technical_hash` changes:

1. Set `status: stale`
2. If this module's `Mxx` disappeared from mục 3, stop and say so. Do not invent a replacement module
3. Diff this module's 4.1 groups. List added, removed, and renamed ids in `stale.changed_features`
4. A removed group that already has `features/<id>/feature.md`: stop and AskQuestion `mod_remove_feature` before deleting that folder and its `feature_draft.md`
5. An added group becomes `deferred` until the user puts it in scope
6. A rewrites changed in-scope drafts and refreshes the module ER index, then V scores every draft from this run plus the module overview
7. A changed feature that already has `test_scenarios.md` is added to `tests.stale` and removed from `tests.skipped` and from `tests.deferred`. The test file stays until the user accepts a new draft. The test question waits until the new `feature.md` is written and that feature's preview is settled again. Ask `mod_inputs_stale` in the same turn when an inputs `working_sha256` also changed, and add every selected id. A redraw that does not change `feature.md` leaves `tests.stale` unchanged

When every overview hash still matches and a `source.inputs` `working_sha256` changed, set `status: stale` and ask `mod_inputs_stale` before A. Ask only when a draft or a final already exists. `keep` with no feature id stores the new hashes and continues at the current role. Any feature id sets `stale.changed_features` to those ids. A rewrites them and refreshes the module ER index. A feature that already has `test_scenarios.md` follows item 7 above. `status: ui`, `tests`, or `completed` does not skip this question.

## Resume after blocked_on_source

Stay blocked while both hashes match the job. When a hash changes and the user says resume, set `stale` and continue at A. If the section named in the upstream request is unchanged, say so and stay blocked.

## Batch mode

Same order. Still **pause** for an open platform row, open conventions, an open design system, an open main layout when the design system is accepted, unresolved scope, unresolved choices, the flow preview when the design system is accepted, required security, or `require_user_approve` before W. After design finals, still pause for the consistency form when a break remains, then for the flow preview when the design system is accepted, and for the test question only after the preview gate is settled, including the test-draft review, before `status: completed`.
