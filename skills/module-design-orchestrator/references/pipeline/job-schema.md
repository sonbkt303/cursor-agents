# ModuleDesignJob Schema

Runtime source of truth: [`../../SKILL.md`](../../SKILL.md).

Artifacts: [`artifact-layout.md`](artifact-layout.md). Interactive protocol: [`interactive-mode.md`](interactive-mode.md).

## Emit contract

1. **When**: After the scope gate, except `single-role` (the job already exists). Platform and conventions finish first and do not emit this job.
2. **Where (chat)**: Fenced YAML under heading `## ModuleDesignJob`.
3. **Where (disk)**: Same YAML at `artifacts.job`. Create `output_dir` if needed. Update the module row on `artifacts/03-modules/index.yaml` in the same turn.
4. **Gate**: No design body in chat until the job is emitted, `platform.ready` is true, the API contract is `accepted` or `deferred`, conventions are `accepted` or `deferred`, `scope.resolved` is true, and `choices.resolved` is true, the design system is `accepted` or `deferred`, and the main layout is `accepted` or `deferred` or the design system is `deferred`. A platform turn emits only `A-foundation/platform_proposal.md`. The host writes `A-foundation/platform_decisions.md`. A contract turn emits only `A-foundation/api_contract_proposal.md`. The host writes `A-foundation/api_contract.md`. A convention turn emits only `A-foundation/coding_convention_proposal.md`. The host writes `A-foundation/coding_conventions.md`. A design-system turn emits only `B-design-system/design_system_proposal.md`. The host writes `B-design-system/design-system.md`, `B-design-system/theme.css`, and `B-design-system/catalog.html`. A main-layout turn emits only `C-main-layout/main_layout_proposal.md`. The host writes `C-main-layout/main-layout.md` and `C-main-layout/main-layout.html`. A choices turn emits only `choice_proposal.md`.

## Disk sync contract

After **every** `## Checkpoint`, rewrite `index.yaml`. Once the module job exists, also rewrite `job.yaml` (full job, not a one-field patch).

| Event | Minimum update |
|-------|----------------|
| Platform proposal written | `index.yaml` `platform.rows` that are still `open` stay `open` |
| Platform row answered | That row `pending`, or `open` with `rounds` incremented on **Other**. Frontend `defer` sets `platform.frontend` to `deferred` and the three frontend rows to `deferred` |
| Platform review copy written | `platform_decisions.md` bullets for every pending row. Accepted bullets stay. Pending rows stay `pending`. `ready` stays false. Keep `platform_proposal.md` |
| Platform review edit | That bullet and its `chosen` value. Increment `platform.review_rounds` |
| Platform confirmed | `platform.ready: true`, every non-deferred row `accepted`. Delete `platform_proposal.md` |
| Contract proposal written | `contract.status` stays `open` |
| Contract review copy written | `api_contract.md` with `Status: open`. Sections stay `pending`. Keep `api_contract_proposal.md` |
| Contract review edit | That section only. Increment `contract.review_rounds` |
| Contract accepted or deferred | `contract.status`, and `api_contract.md`. Delete `api_contract_proposal.md` |
| Convention proposal written | `conventions.status` stays `open` |
| Convention review copy written | `coding_conventions.md` with `Status: open`. Sections stay `pending`. Keep `coding_convention_proposal.md` |
| Convention review edit | That section only. Increment `conventions.review_rounds` |
| Conventions accepted or deferred | `conventions.status`, and `coding_conventions.md`. Delete `coding_convention_proposal.md` |
| Design-system proposal written | `design_system.status` stays `open` |
| Design-system review copy written | `B-design-system/design-system.md` with `Status: open`, plus `theme.css` and `catalog.html`. Sections stay `pending`. Keep `design_system_proposal.md` |
| Design-system review edit | That section and `theme.css` when needed. Update `catalog.html` and `main-layout.html` when that file exists (copy `theme.css`, refresh `ds-meta`, rewrite markup when `ds-*` names or structure changed). **Merge `design_system.sync_plan`** per `user-question-pack.md` (Design-system review edit). Set `design_system.previews_dirty` when any non-skipped feature preview folder exists. Do not edit feature `ui-preview/` folders. Increment `design_system.review_rounds` |
| Design system accepted or deferred | `design_system.status`, and `B-design-system/design-system.md`. Delete `design_system_proposal.md`. When accepted and `previews_dirty`, `interactive.next_role: user_ds_preview_sync` until `mod_ds_preview_sync` is settled |
| Design-system preview sync answered | `design_system.previews_dirty: false`, clear `preview_sync_selected` and `preview_sync_mode`, **reset `sync_plan` to empty**, set `theme_synced_hash` from current `theme.css` when W synced at least one id. Synced ids: drop from `ui.delivered` and `ui.stale`. Skipped ids on `skip` / unselected: add to `ui.stale`, remove from `ui.delivered` |
| Main-layout proposal written | `layout.status` stays `open` |
| Main-layout review copy written | `C-main-layout/main-layout.md` with `Status: open`, plus `main-layout.html`. Sections stay `pending`. Keep `main_layout_proposal.md` |
| Main-layout review edit | That section, and `main-layout.html`. A navigation-only edit does not mark `ui.stale`. A regions edit that changes the content area resyncs the sidebar and top bar into every post-login file under `ui-preview/<id>/` and marks those ids `ui.stale`. Increment `layout.review_rounds` |
| Main layout accepted or deferred | `layout.status`, and `C-main-layout/main-layout.md`. Delete `main_layout_proposal.md` |
| Module menu answered | `layout.nav_asked` for that module id. **Add** updates the menu in `main-layout.md` and `main-layout.html` only |
| Preview files written | `ui.status: review`, `interactive.next_role: user_ui_review` |
| Preview accepted | `ui.delivered`, drop those ids from `ui.stale`. Continue to tests only when the preview gate is settled |
| Scope answered | Full job + `source.*` hashes + `scope.features` + `scope.note` |
| Choice proposal written | `interactive.next_role` → `user_choices`, or `A` when `Open: none` |
| Choices answered | `choices.resolved: true`, `choices.accepted`, `choices.for_features` |
| Inputs refreshed | `source.inputs` replaced from each manifest row with `extract_status` `ok` or `native` |
| Hash mismatch | `status: stale`, `stale.changed_features`, `stale.is_stale: true`. An inputs-only change asks `mod_inputs_stale` before A |
| A done | `interactive.*` |
| V done | `review.*`, `interactive.next_role` → `S` or `user_review` |
| S done | `security.*` |
| User gate | `user_gate.*`, `status` → `approved_for_write` when writer is approved |
| Design feedback | `user_gate.feedback_class: design`, `retry.architecture: 0`, `status: draft` |
| Source feedback | `user_gate.feedback_class`, `status: blocked_on_source` |
| W design done | Run the consistency gate before the menu question, preview, or tests. `interactive.next_role: user_layout_nav` when that gate is `clear` or `stopped`, the main layout is accepted, and this module is not in `layout.nav_asked`. Otherwise `status: ui` and `interactive.next_role: user_ui` when `previews_dirty` is true set `user_ds_preview_sync`; when the design system is accepted and a draw candidate remains. A folder that is not yet in `ui.delivered` sets `interactive.next_role: user_ui_review`. Otherwise `status: tests` and `interactive.next_role: user_tests` only when the preview gate is settled and a test candidate remains; otherwise `status: completed` |
| Consistency scan | `index.yaml` `consistency.*`. Ask when a break remains and `round` is below 6. Store `resume_next` |
| Consistency answer | `consistency.items`, `kept`, `later`, `round`. `now` queues that layer. `expected` sets `expected` true and does not apply |
| Consistency apply | One queued layer. Another module sets `consistency.handoff` and that index row to `consistency` |
| Test question | `tests.selected` or `tests.deferred`. Later with no candidate left sets `tests.status` to `deferred` and `status: completed`. Do not add those ids to `tests.skipped` |
| Test draft written | `tests.status: review`, `interactive.next_role: user_test_review` |
| Test file written | `tests.delivered`, drop those ids from `tests.stale`. `status: completed` when no candidate remains |
| Retry / abort | `retry.*`, `status` |

**Resume:** `artifacts/03-modules` reads `index.yaml` and continues at the first open project gate. A module `output_dir` reads that `job.yaml`. Recompute both source hashes and run `extract_inputs.py` on each `inputs/` directory that exists. Do not reset the manifest unless the user starts a new module job. If platform is not ready, return to the platform gate before the contract, conventions, choices, or drafts. If the contract is `open`, run that gate before conventions. If conventions are `open`, run that gate before the design system. If the design system is `open`, run that gate before the main layout, choices, or drafts. If the design system is `accepted` and the main layout is `open`, run that gate before choices or drafts. A deferred design system skips the main layout. When `status` is `ui` and the overview hashes and `source.inputs` hashes still match, continue at `interactive.next_role` and do not return to A. When `status` is `tests` and those hashes still match, continue at `interactive.next_role` and do not return to A. When `status` is `completed` and this module folder is resumed, or the user says `Tests: resume`, remove every id from `tests.deferred` and ask the test question when a candidate remains and the preview gate is settled. A stop after the test answer `later`, and a new module, leave `tests.deferred` in place. When `consistency.status` is `applying`, continue the handoff or the reopened gate first. When `later` is non-empty, `asked_later` is false, and `expected` is false, ask the consistency form before preview or tests.

**Other project:** Different `project_name` in `index.yaml` → AskQuestion (archive or overwrite) before replacing `artifacts/03-modules/`.

## Fields

```yaml
job_type: module_design
job_id: "<mxx-slug>"  # manifest only — the directory name is <Mxx>-<slug>
trigger: chat

execution_mode: interactive  # interactive | batch | single-role

customer_name: "<from technical overview job>"
project_name: "<from technical overview job>"
locale: vi  # vi | en

status: draft  # draft | blocked | stale | platform | approved_for_write | ui | tests | completed | aborted | blocked_on_source

output_dir: "artifacts/03-modules/M01-auth-rbac"
template_module: "templates/module-overview-template.md"
template_feature: "templates/feature-design-template.md"
template_tests: "templates/test-scenarios-template.md"

source:
  business_overview: "artifacts/01-business-discovery/business_overview.md"
  business_job: "artifacts/01-business-discovery/job.yaml"
  technical_overview: "artifacts/02-technical-overview/technical_overview.md"
  technical_job: "artifacts/02-technical-overview/job.yaml"
  technical_decisions: "artifacts/02-technical-overview/decisions.md"
  business_hash: "<sha256 hex>"
  technical_hash: "<sha256 hex>"
  inputs: []  # ok or native rows only: path, original, kind, source_sha256, working_sha256. Names are snake_case
  module:
    id: M01
    name: "<subsystem name>"
    slug: auth-rbac
    section: "4.1.n"

platform:
  ready: false  # copy of index.yaml. True when every required row is accepted, or a frontend row is deferred

choices:
  resolved: false  # true after the user answers, or when the proposal says Open: none
  for_features: []  # in_scope ids this gate already covered
  proposal: "artifacts/03-modules/M01-auth-rbac/choice_proposal.md"
  accepted: []  # { id, layer, feature_id, decision, chosen, rejected, status }

scope:
  resolved: false
  note: ""  # emphasis for this design run. Does not add, drop, merge, or rename a 4.1 group
  features:
    - id: auth              # English kebab-case, stable once a draft exists
      name: "Xác thực"
      status: in_scope      # in_scope | deferred
      security_sensitive: true

quality_gate:
  score_threshold: 75
  min_dimension_score: 60
  require_user_approve: true

artifacts:
  job: "artifacts/03-modules/M01-auth-rbac/job.yaml"
  index: "artifacts/03-modules/index.yaml"
  platform_decisions: "artifacts/03-modules/A-foundation/platform_decisions.md"
  platform_proposal: "artifacts/03-modules/A-foundation/platform_proposal.md"
  api_contract: "artifacts/03-modules/A-foundation/api_contract.md"
  api_contract_proposal: "artifacts/03-modules/A-foundation/api_contract_proposal.md"
  coding_conventions: "artifacts/03-modules/A-foundation/coding_conventions.md"
  coding_convention_proposal: "artifacts/03-modules/A-foundation/coding_convention_proposal.md"
  design_system: "artifacts/03-modules/B-design-system/design-system.md"
  design_system_theme: "artifacts/03-modules/B-design-system/theme.css"
  design_system_catalog: "artifacts/03-modules/B-design-system/catalog.html"
  design_system_proposal: "artifacts/03-modules/B-design-system/design_system_proposal.md"
  main_layout: "artifacts/03-modules/C-main-layout/main-layout.md"
  main_layout_html: "artifacts/03-modules/C-main-layout/main-layout.html"
  main_layout_proposal: "artifacts/03-modules/C-main-layout/main_layout_proposal.md"
  choice_proposal: "artifacts/03-modules/M01-auth-rbac/choice_proposal.md"
  module_overview_draft: "artifacts/03-modules/M01-auth-rbac/module_overview_draft.md"
  module_overview: "artifacts/03-modules/M01-auth-rbac/module_overview.md"
  review_report: "artifacts/03-modules/M01-auth-rbac/review_report.md"
  upstream_change_request: "artifacts/03-modules/M01-auth-rbac/upstream_change_request.md"
  features:
    - id: auth
      draft: "artifacts/03-modules/M01-auth-rbac/features/auth/feature_draft.md"
      final: "artifacts/03-modules/M01-auth-rbac/features/auth/feature.md"
      test_draft: "artifacts/03-modules/M01-auth-rbac/features/auth/test_scenarios_draft.md"
      test_final: "artifacts/03-modules/M01-auth-rbac/features/auth/test_scenarios.md"
      preview: "artifacts/03-modules/M01-auth-rbac/ui-preview/auth/"

stale:
  is_stale: false
  changed_features: []  # feature ids whose 4.1 group changed, plus "module" when the boundary changed

review:
  module_score: null
  module_verdict: null  # PASS | PASS_WITH_NOTES | FAIL
  features: {}          # id -> { score, verdict }
  gate: null            # PASS | PASS_WITH_NOTES | FAIL

security:
  required: false
  verdict: null  # PASS | PASS_WITH_NOTES | FAIL | skipped

user_gate:
  approved_for_writer: false
  override_threshold: false
  feedback: ""
  feedback_class: ""  # design | technical_source | business_source

ui:
  status: open  # open | drafting | review | skipped | completed
  skipped: []
  selected: []
  delivered: []
  stale: []
  review_rounds: 0  # rewrites of a preview that did not match feature.md. max 6

tests:
  status: open  # open | drafting | review | deferred | skipped | completed
  deferred: []   # ids left for a later resume of this module. Not candidates until that resume or Tests: resume
  skipped: []    # ids already recorded as not written. New answers do not add ids here
  selected: []   # ids being written this round
  delivered: []  # ids whose test_scenarios.md was written by this gate
  stale: []      # ids whose feature.md changed after a test file existed
  review_rounds: 0  # edits of the test draft. max 6

retry:
  architecture: 0  # consecutive review or security FAILs; design feedback resets to 0
  max_per_role: 2

interactive:
  next_role: platform  # platform | user_platform | user_platform_review | user_contract_next | contract | user_contract | user_contract_review | user_platform_next | conventions | user_conventions | user_conventions_review | user_design_system_next | design_system | user_design_system | user_design_system_review | user_layout_next | layout | user_layout | user_layout_review | user_layout_nav | user_scope | user_choices | A | V | S | user_review | W | user_ui | ui_write | user_ui_review | user_tests | test_draft | user_test_review | test_write | user_consistency | done | blocked_on_source
  completed_roles: []
```

## Status transitions

```text
(no job) → platform (a required platform row is not confirmed)
platform → contract (user confirmed platform_decisions.md, chose to define the API contract, and the contract is open)
platform → conventions (user confirmed platform_decisions.md, the contract is accepted or deferred, the user chose to define conventions, and conventions are open)
contract → conventions (user confirmed or deferred api_contract.md, chose to define conventions, and conventions are open)
contract → (no job) scope (user confirmed or deferred api_contract.md, and conventions are already accepted or deferred)
conventions → design_system (user confirmed or deferred coding_conventions.md, chose to define the design system, and it is open)
conventions → layout (user confirmed or deferred coding_conventions.md, the design system is already accepted, and the layout is open)
conventions → (no job) scope (user confirmed or deferred coding_conventions.md, and the design system is deferred, or the layout is already accepted or deferred)
design_system → layout (user accepted the design system, layout is open, and the consistency gate is clear or stopped)
design_system → (no job) scope (user deferred the design system, or the layout is already accepted or deferred, and the consistency gate is clear or stopped)
layout → (no job) scope (user confirmed or deferred the main layout, and the consistency gate is clear or stopped)
project gate accept → user_consistency (platform, the API contract, conventions, the design system, or the main layout was just accepted and the scan found a break)
(no job) → draft (scope resolved)
draft → platform (Adjust platform, or a resume whose required rows are not confirmed)
platform → draft (user confirmed the new platform file, the contract and conventions are accepted or deferred, and this module job already exists)
draft → contract (an accepted contract was cleared by Adjust platform, after the new platform file is confirmed)
draft → conventions (accepted conventions were cleared by Adjust platform, after the new platform file is confirmed and the contract is accepted or deferred)
draft → draft (choice proposal answered, or Open: none)
draft → stale (business, technical, or inputs working hash changed)
stale → draft (A started on the delta)
draft → approved_for_write (module gate PASS/notes + user approve)
approved_for_write → ui (design finals exist, the consistency gate is clear or stopped, the design system is accepted, and a draw candidate remains or a preview review is still open)
approved_for_write → tests (design finals exist, the consistency gate is clear or stopped, the preview gate is settled, and a test candidate remains)
ui → tests (the user skips the preview candidates, or every in-scope preview is settled, and a test candidate remains)
ui → completed (the preview gate is settled and no test candidate remains)
ui → ui (the preview is written, or the user asks to redraw it so it matches feature.md)
ui → draft (the user says the business flow is wrong)
approved_for_write → user_consistency (design finals exist and the consistency scan found a break)
user_consistency → platform | contract | conventions | design_system | layout | draft | ui | tests | blocked_on_source | resume_next
user_consistency → resume_next (the user chose đầu ra đã đúng, or the round cap stopped the loop, or nothing was queued)
approved_for_write → completed (design finals exist, the consistency gate is clear or stopped, the preview gate is settled, and no test candidate remains)
tests → completed (the user defers the candidates, or every selected test file is written and no candidate remains)
tests → tests (the test draft is written, or the user asks to revise it)
completed → ui (resume finds an accepted design system and a preview that is not settled — missing folder, ui.stale, or HTML not yet accepted)
completed → tests (resume of this module folder, or Tests: resume, clears tests.deferred and finds a test candidate whose preview is settled)
draft → blocked_on_source (feedback class is technical_source or business_source)
blocked_on_source → stale (a source hash changed and the user said resume)
* → aborted
```

A project-gate arrow above is taken only when the consistency gate is `clear` or `stopped`. A break sets `interactive.next_role` to `user_consistency` first.

The preview gate is settled when `design_system.status` is not `accepted`, or every in-scope id is in `ui.skipped` or in `ui.delivered` and not in `ui.stale`. An id with `ui-preview/<id>/index.html` that is not in `ui.delivered` is still open: ask `mod_ui_review`, not the test question. `redraw`, a design-system sync, and a layout chrome copy do not add the id to `tests.stale`. A replacement of `feature.md` does, and the test question waits until that preview is settled again.

## index.yaml

Project gates live on this file. `modules` has one row per module. The host updates that row's `status` to match the job.

```yaml
project_name: "<same as the jobs>"
customer_name: "<same as the jobs>"
blocked_on_source: false
platform:
  ready: false
  review_rounds: 0   # edits of platform_decisions.md. max 6. Not the per-row rounds
  frontend: undecided   # undecided | yes | deferred. Missing means undecided
  rows:
    P-infra: { status: open, chosen: "", rejected: "", rounds: 0 }          # open | pending | accepted | deferred. rounds max 6
    P-database: { status: open, chosen: "", rejected: "", rounds: 0 }
    P-runtime: { status: open, chosen: "", rejected: "", rounds: 0 }
    P-backend: { status: open, chosen: "", rejected: "", rounds: 0 }
    P-api: { status: open, chosen: "", rejected: "", rounds: 0 }
    P-auth: { status: open, chosen: "", rejected: "", rounds: 0 }
    P-frontend: { status: open, chosen: "", rejected: "", rounds: 0 }       # deferred only when platform.frontend is deferred
    P-frontend-build: { status: open, chosen: "", rejected: "", rounds: 0 }
    P-frontend-style: { status: open, chosen: "", rejected: "", rounds: 0 }
contract:
  status: open   # open | accepted | deferred
  review_rounds: 0   # edits of api_contract.md. max 6
  sections:
    success: { status: open, rounds: 0 }       # open | pending | accepted
    error: { status: open, rounds: 0 }
    codes: { status: open, rounds: 0 }
    pagination: { status: open, rounds: 0 }
conventions:
  status: open   # open | accepted | deferred
  review_rounds: 0   # edits of coding_conventions.md. max 6
  sections:
    naming: { status: open, rounds: 0 }             # open | pending | accepted
    source_tree: { status: open, rounds: 0 }
    errors_logs_tests: { status: open, rounds: 0 }
design_system:
  status: open   # open | accepted | deferred
  review_rounds: 0   # edits of design-system.md. max 6
  previews_dirty: false   # true after a review edit while feature preview folders exist; cleared after mod_ds_preview_sync
  markup_dirty: false   # true when sync_plan needs tier B–E on feature HTML (not CSS paste alone)
  preview_sync_mode: targeted   # targeted | full — full forces tier E markup rewrite; cleared after sync settles
  preview_sync_selected: []   # transient: [{ module, ids: [...] }] while W runs a design-system preview sync
  theme_synced_hash: ""   # sha256 of theme.css after last successful design-system preview sync; empty until first sync
  sync_plan:   # merged across open review edits since previews last aligned; cleared after sync or defer
    tokens: false          # @theme or token bullets changed
    component_styles: false   # ds-* @apply rules changed; class names unchanged
    preview_meta: false    # Preview section / ds-meta rule changed
    catalog_icons: false   # icon SVG set or ds-icon rules changed in catalog
    class_renames: []      # [{ from: ds-old, to: ds-new }]
    component_structure: []   # component groups whose DOM pattern changed: dialog, table, button, form, toast, ...
  sections:
    tokens: { status: open, rounds: 0 }        # open | pending | accepted
    components: { status: open, rounds: 0 }
    preview: { status: open, rounds: 0 }
layout:
  status: open   # open | accepted | deferred. Stays open, and is not asked, while the design system is deferred
  review_rounds: 0   # edits of main-layout.md. max 6
  nav_asked: []  # { module, decision: added | skipped, label }
  sections:
    regions: { status: open, rounds: 0 }       # open | pending | accepted
    navigation: { status: open, rounds: 0 }
    context: { status: open, rounds: 0 }
consistency:
  round: 0
  max_rounds: 6
  status: clear    # clear | review | applying | stopped
  expected: false
  asked_later: false
  resume_next: done
  origin: { layer: "", module: "", feature: "", summary: "" }
  handoff: { module: "", path: "", features: [] }
  kept: []         # fingerprints. A kept pair is not asked again
  later: []        # fingerprints hidden until the next resume
  noted: []        # { module, reason }. No folder, so no design job
  items: []        # { id, layer, module, feature, path, fingerprint, summary, decision, status }
modules:
  - id: M01
    slug: auth-rbac
    name: "Người dùng và Phân quyền"
    path: artifacts/03-modules/M01-auth-rbac
    status: draft   # plus consistency while a handoff is waiting on this module
```

`platform.ready`, `contract.status`, and `conventions.status` on the index are the project source of truth. A module job copies `platform.ready`. A row `rounds` increments only when the user sends **Other** on that row and A rewrites that section of the proposal. `review_rounds` increments only when the host writes a valid edit to the review file.

A missing `contract` key is `open`, unless `api_contract.md` already says `Status: accepted` or `Status: deferred`. A missing `conventions` key is `open`, unless `coding_conventions.md` already says `Status: accepted` or `Status: deferred`. A missing `design_system` key is `open`, unless `B-design-system/design-system.md` already says `Status: accepted` or `Status: deferred`. A missing `layout` key is `open`, unless `C-main-layout/main-layout.md` already says `Status: accepted` or `Status: deferred`. A missing `platform` key is `open`. A missing `platform.frontend` is `undecided`. Do not treat missing frontend bullets as `deferred`.

On resume, a bullet already in `platform_decisions.md` keeps that row `accepted` and copies `chosen` from the text after the colon. A required ID with no bullet is `open`. If any required row is `open`, or `platform.frontend` is `undecided`, set `ready` false. An older file that only has `P-runtime`, `P-database`, `P-api`, and `P-auth` stays valid for those four. Resume asks `P-infra`, `P-backend`, and the frontend gate. It does not ask the four again. An older table that still contains those four IDs is rewritten as bullets the next time the host writes the file, after the missing rows are collected. `P-error` and `P-pagination` are retired. The host removes them the next time it writes the file. Until then they are ignored. Success, error, codes, and pagination live in `api_contract.md`.

## platform_decisions.md

System-wide. Survives every module job. A and W read it. The host writes it. A does not. The file is the locked stack once `platform.ready` is true. Until then it is the review copy: every non-deferred required bullet exists, pending rows stay `pending`, accepted bullets stay, and `ready` stays false.

Rejected options, status, and dates stay on `index.yaml`. `platform_proposal.md` holds them until the host deletes that file, when `platform.ready` becomes true. They are not fields of this file.

Language: the whole file is English. Headings, the intro, labels, and the technology after each colon stay English even when `locale` is `vi`. Chat questions and `## Tóm tắt` still follow `locale`. Do not translate this file into Vietnamese.

```markdown
# Platform decisions

Shared stack for every module. One technology per item. Infra, then backend, then frontend. Naming, source layout, and the JSON contract are not in this file.

- **P-infra** — Infra: Docker Compose
- **P-database** — Database: PostgreSQL 16
- **P-runtime** — Runtime: Node.js 22
- **P-backend** — Backend: NestJS 11
- **P-api** — API: REST JSON
- **P-auth** — Auth: JWT
- **P-frontend** — Frontend: React 19
- **P-frontend-build** — Frontend build: Vite 6
- **P-frontend-style** — Frontend style: Tailwind CSS 4
```

Rules for every bullet:

- The required IDs, in this order, one bullet each: `P-infra`, `P-database`, `P-runtime`, `P-backend`, `P-api`, `P-auth`, then the three frontend IDs. Omit the frontend IDs when `platform.frontend` is `deferred`.
- The text after the colon is one technology, in English. No `or`, no Vietnamese wording, no `TBD`, no `latest`.
- `P-runtime`, `P-database`, `P-backend`, `P-frontend`, `P-frontend-build`, and `P-frontend-style` include a major version (`Node.js 22`, `PostgreSQL 16`, `NestJS 11`, `React 19`, `Vite 6`, `Tailwind CSS 4`). A name alone is not valid.
- `P-infra`, `P-api`, and `P-auth` include a version only when the mechanism has one (`OAuth 2.1`). `Docker Compose`, `REST JSON`, and `JWT` need none.
- A constraint is a nested bullet under that ID. Do not put naming, source tree, tests, or a JSON envelope here.

`platform.ready` becomes true only when the user confirms this file and every non-deferred required row is present. Later jobs reuse those bullets. A new engine is a new proposal the user must confirm. It replaces that bullet. `Adjust platform` sets `ready` false, sets `review_rounds` to 0, sets `frontend` to `undecided`, sets all nine rows back to `open`, deletes this file, clears `choices.accepted`, and sets `choices.resolved` false. When the contract was `accepted`, set `contract.status` to `open`, set `contract.review_rounds` to 0, and set every contract section to `open` after the new file is confirmed. A `deferred` contract stays deferred. When conventions were `accepted`, set `conventions.status` to `open`, set `conventions.review_rounds` to 0, and set every convention section to `open` after the new file is confirmed. A `deferred` convention stays deferred. When the design system was `accepted`, set `design_system.status` to `open`, set `design_system.review_rounds` to 0, and set every design-system section to `open` after the new file is confirmed. A `deferred` design system stays deferred. Delete `B-design-system/` when it returns to `open`. When the main layout was `accepted`, set `layout.status` to `open`, set `layout.review_rounds` to 0, set every layout section to `open`, and delete `C-main-layout/` after the new file is confirmed. A `deferred` layout stays deferred.

Optional integration bullets, one at a time, only after the user accepts that bullet. Same shape. They sit below the required bullets. They do not change `platform.ready`.

| ID | Label | When to add |
|----|-------|-------------|
| P-id | Id | Every module uses the same identifier type |
| P-time | Time | Every module uses the same time standard |

## api_contract.md

Project-wide JSON contract between backend and frontend. Not a platform bullet. The host writes it when every contract section is `pending`, with `Status: open`. The proposal stays until the contract is `accepted` or `deferred`. `contract.status` stays `open` until the user confirms the file. Review does not score it. A design turn cites it and does not copy a second envelope into a feature.

Language: the whole file is English, including section headings and the shapes copied from the proposal. This does not follow `locale`. `Status` stays one of `open`, `accepted`, or `deferred`.

```markdown
# API contract

Status: open | accepted | deferred

Shared JSON contract between backend and frontend. Follows the locked P-api bullet.

## Success

## Error

## Codes

## Pagination
```

Default, when the user adds no further description for a section. Success and error share one object. Fields, in this order: `error`, `data`, `message`, `detail`. Do not add `code`, `meta`, or `details` unless the user describes that change.

Success:

```json
{ "error": null, "data": {}, "message": "success", "detail": null }
```

`error` is null. `message` is the literal `success`. `data` is the resource or the list. `detail` is null.

Error:

```json
{ "error": "common_001", "data": null, "message": "Request failed", "detail": null }
```

`error` is an opaque code. `data` is null. `message` is a short client-safe sentence and is not the meaning of the code. `detail` is null, or a short note that does not name the failed check, the missing record, or whether an account exists.

Codes use `<domain>_<nnn>` with a three-digit number. Shared codes start at `common_001`. A feature code uses that feature's domain, for example `auth_001`. The token itself does not describe the failure. Reject `auth.validation_failed`, `auth.invalid_credentials`, `common.not_found`, and any code whose words name the check. That wording tells an attacker which branch ran. List each number's meaning in this file for implementers only. Do not copy that meaning into `error`, `message`, or `detail`.

A list puts `items`, `cursor`, and `limit` inside `data`. `cursor` is null on the last page. `error` stays null and `message` stays `success`.

An **Other** description replaces only the named section. It does not drop the opaque-code rule unless the user explicitly asks for a descriptive code. When they do, the proposal states the disclosure risk in one sentence and still records their text.

`Status: deferred` does not block scope or design. `Contract: resume` sets the index back to `open`, sets `review_rounds` to 0, sets every section to `open`, deletes this file, and A writes a new proposal.

## api_contract_proposal.md

Temporary. A writes it only when `platform.ready` is true, `contract.status` is `open`, and `api_contract.md` is not already the review copy. Not a styled document. Sections, in order: Success, Error, Codes, Pagination. Each section has `Status`, one recommended shape, one rejected shape, and why. With no further user description, the recommended shapes are the default above. The shapes follow the locked `P-api` bullet. The file does not choose a stack row. The host deletes it when the contract is `accepted` or `deferred`, not when the review copy is written.

## coding_conventions.md

Project-wide. Not a platform bullet. The host writes it when every convention section is `pending`, with `Status: open`. The proposal stays until conventions are `accepted` or `deferred`. `conventions.status` stays `open` until the user confirms the file. Review does not score it. A design turn does not copy it into a feature.

Language: the whole file is English, including section headings and the practices copied from the proposal. This does not follow `locale`. `Status` stays one of `open`, `accepted`, or `deferred`.

```markdown
# Coding conventions

Status: open | accepted | deferred

Guide for implementers. Follows the locked platform bullets and, when accepted, `api_contract.md`. Describes how to write code. It does not choose a stack row or a JSON envelope.

## Naming

## Source tree

## Errors, logs, tests
```

`Status: deferred` does not block scope or design. `Conventions: resume` sets the index back to `open` and A writes a new proposal.

## coding_convention_proposal.md

Temporary. A writes it only when `platform.ready` is true, the contract is `accepted` or `deferred`, `conventions.status` is `open`, and `coding_conventions.md` is not already the review copy. Not a styled document. Sections, in order: Naming, Source tree, Errors logs tests. Each section has `Status`, one recommended practice, one rejected practice, and why. The practices follow the locked platform bullets. When the contract is accepted, the errors section cites that file and does not invent an envelope. When the contract is deferred, the errors section does not invent an envelope. The file does not choose a stack row. The host deletes it when conventions are `accepted` or `deferred`, not when the review copy is written.


## design-system.md

Project-wide. Not a platform bullet. The host writes `artifacts/03-modules/B-design-system/design-system.md` and `theme.css` when every design-system section is `pending`, with `Status: open`. The proposal stays until the design system is `accepted` or `deferred`. The same turn writes `catalog.html` by inlining `theme.css`. `design_system.status` stays `open` until the user confirms the files. Review does not score them. A feature preview uses `ds-*` and does not add a color, a type size, a spacing step, or a one-off class. The Components section is a minimum kit, not one component. It names a logo mark and wordmark, the color roles, one sans and one mono with the type scale kicker, title, body, and caption, button sizes sm, md, and lg on each intent plus a disabled state, input, select, and textarea at one height and full width inside a dialog, checkbox, a confirm dialog split into header, body, and footer, a transient toast separate from an inline callout, table, empty, badge, pagination, and six icons at one size and one stroke: add, edit, delete, search, close, warning. Tokens include only four spacing steps: 2xs from label to control, xs between buttons, sm between fields and between dialog header and body, md for dialog padding and table cell padding. Table columns use that horizontal cell padding. Rows use the xs vertical padding. The actions column is end-aligned. Tables use border-collapse and have no gap between columns. catalog.html renders every variant. A missing group is a Components edit. Do not add a review question per component. A feature page only composes these classes.

Language: the markdown file is English. This does not follow `locale`. Visible copy inside later feature HTML follows the job `locale`. `Status` stays one of `open`, `accepted`, or `deferred`.

```markdown
# Design system

Status: open | accepted | deferred

Visual language for flow previews and for the later UI. Follows the locked P-frontend-style bullet. Does not choose a stack row.

## Tokens

## Components

## Preview
```

The Components section is a minimum kit, not one component. It names a logo mark and wordmark, the color roles, one sans and one mono with the type scale kicker, title, body, and caption, button sizes sm, md, and lg on each intent plus a disabled state, input, select, and textarea at one height and full width inside a dialog, checkbox, a confirm dialog split into header, body, and footer, a transient toast separate from an inline callout, table, empty, badge, pagination, and six icons at one size and one stroke: add, edit, delete, search, close, warning. Tokens include only four spacing steps: 2xs from label to control, xs between buttons, sm between fields and between dialog header and body, md for dialog padding and table cell padding. Table columns use that horizontal cell padding. Rows use the xs vertical padding. The actions column is end-aligned. Tables use border-collapse and have no gap between columns. catalog.html renders every variant. A missing group is a Components edit. Do not add a review question per component. A feature page only composes these classes.

The rejected Components choice is a thin set: one button size, one font, a dot for a logo, and a dialog that is only a padded box.

`theme.css` follows `P-frontend-style`:

- The bullet names Tailwind, including a major version. `theme.css` is that major's stylesheet. It starts with `@import "tailwindcss"`, then one `@theme` block, then `@layer components`. Each component is one `ds-*` class that `@apply`s utilities from that major. `catalog.html` and every feature preview load `https://cdn.jsdelivr.net/npm/@tailwindcss/browser@<major>` and inline this file in `<style type="text/tailwindcss">`. The browser build rejects a local `@import`, so the style tag is a copy. Do not edit tokens in the HTML. While `design_system.status` is `open`, an edit updates `catalog.html` and `main-layout.html` only, merges `design_system.sync_plan`, and sets `previews_dirty` when feature preview folders exist. After accept, **W** syncs selected feature previews only when the user chooses on `mod_ds_preview_sync`. **Targeted sync** (`preview_sync_mode: targeted`) applies only what `sync_plan` needs: tier A always pastes `theme.css` and refreshes `ds-meta` when `tokens`, `component_styles`, or `preview_meta`; tier B applies `class_renames`; tier C updates reused icon SVG from `catalog.html`; tier D rewrites markup only for nodes using classes in `component_structure`; tier E full-page rewrite runs only when `preview_sync_mode` is `full` or a lower tier cannot complete safely. Screens, fields, step order, and sample data stay as in `feature.md`. Menu labels and sample content on `main-layout.html` stay. A missing class is a design-system edit. The sync does not add those ids to `tests.stale`.
- The bullet is `deferred`, or it names another style tool. `theme.css` is plain CSS. Tokens are custom properties. Components are the same `ds-*` class names, written with those variables. HTML links `theme.css` with `<link rel="stylesheet">`. `design-system.md` says the implementation maps each `ds-*` class onto the locked style tool.

A later UI copies `theme.css` and the `ds-*` names. It does not restyle a feature page to change the system. Flow previews and `main-layout.html` strictly follow the accepted files. The design system is the source of truth for tokens and components. `feature.md` is the source of truth for screens and flow. `Status: deferred` does not block scope or module design. It does skip flow previews. `Design system: resume` sets the index back to `open`, sets `review_rounds` to 0, sets every section to `open`, and deletes `B-design-system/`.

## design_system_proposal.md

Temporary. A writes it only when `platform.ready` is true, the contract and conventions are `accepted` or `deferred`, `design_system.status` is `open`, and `design-system.md` is not already the review copy. Not a styled document. Sections, in order: Tokens, Components, Preview. Each section has `Status`, one recommended choice, one rejected choice, and why. The choices follow the locked `P-frontend-style` bullet. The file does not choose a stack row. The Components choice is the minimum kit above, not a single component. The host deletes it when the design system is `accepted` or `deferred`, not when the review copy is written.

## main-layout.md

Project-wide. Not a platform bullet. Asked only after the design system is `accepted`. A deferred design system skips this gate and leaves `layout.status` at `open`. The host writes `artifacts/03-modules/C-main-layout/main-layout.md` and `main-layout.html` when every layout section is `pending`, with `Status: open`. The proposal stays until the layout is `accepted` or `deferred`. `layout.status` stays `open` until the user confirms the mock. Review does not score them.

The page the user opens is `main-layout.html`. It is one post-login contextual mock: a sidebar, a top bar (page title and the utility cluster the product needs, such as language and the signed-in user), and a main area filled with sample content. Sample numbers, names, and rows are labeled as samples. They are not a feature spec and they do not lock a dashboard feature. Login, password reset, and any other screen shown before a successful login are not on this page.

Markup uses `ds-*` classes from `B-design-system/theme.css` only and strictly follows the accepted design system. Do not add a color, a type size, a spacing step, or a one-off class. A missing class is a design-system edit. Do not add a second stylesheet. While the design system is `open`, this file tracks draft edits with `catalog.html`. After accept, a full resync runs only when the user selects previews on `mod_ds_preview_sync`. Menu labels and sample content stay.

Menu labels in the first accepted file are illustrative. After a module overview is written, `mod_layout_nav_add` asks once whether to append that module's name. The answer is stored on `layout.nav_asked`. **Add** updates the menu in both files and does not mark `ui.stale`. **Skip** records the decision and does not edit the menu.

One main layout per project. A second post-login layout exists only when the user says there are two experiences after login.

Language: the markdown file is English. This does not follow `locale`. Visible sample copy in `main-layout.html` follows the job `locale`. `Status` stays one of `open`, `accepted`, or `deferred`.

```markdown
# Main layout

Status: open | accepted | deferred

Post-login contextual mock. Tokens and components come from the design system. Sample content in the main area is not a feature spec.

## Regions

## Navigation

## Context
```

`Status: deferred` does not block scope or module design. `Layout: resume` sets the index back to `open`, sets `review_rounds` to 0, sets every section to `open`, deletes `C-main-layout/`, and marks existing post-login preview ids `ui.stale`. `Layout: revise` sets status back to `open`, keeps `C-main-layout/`, resets `review_rounds` to 0, and asks `mod_layout_review`.

A navigation-only review edit rewrites the menu on `main-layout.html` and does not mark `ui.stale`. A regions edit that changes what the content area must contain copies the sidebar and top bar into every existing post-login file under `ui-preview/<id>/` and marks those ids `ui.stale`.

## main_layout_proposal.md

Temporary. A writes it only when `platform.ready` is true, the contract and conventions are `accepted` or `deferred`, `design_system.status` is `accepted`, `layout.status` is `open`, and `main-layout.md` is not already the review copy. Not a styled document. Sections, in order: Regions, Navigation, Context. Each section has `Status`, one recommended choice, one rejected choice, and why. The choices follow the locked design system and do not choose a stack row. The host deletes the proposal when the layout is `accepted` or `deferred`, not when the review copy is written.

## ui-preview

One module. Written by W after design finals, and only when the design system is `accepted`. The module hub is `ui-preview/index.html`. Each selected in-scope feature is the folder `ui-preview/<id>/`. `<id>` is the English feature id. Do not prefix the folder with the module code. A deferred feature has no folder. `ui.delivered`, `ui.stale`, and `ui.skipped` stay lists of feature ids. A candidate is missing when `ui-preview/<id>/index.html` is missing.

`ui-preview/<id>/index.html` is the scenario map. It opens with `ds-banner`, then `ds-meta` (module, feature, preview path, `P-frontend-style`, source links, spec precedence (`feature.md` for screens and flow, the design system for tokens and components), then the title, then a **usage-scenario strip**: `ds-steps` and one `ds-step` per user task, in dependency order taken from mục 1, mục 2, mục 3, and mục 6. A later step uses only an entity an earlier step creates. Each step that has a screen links to that screen file. A task the design does not name is a gap step and has no file.

One HTML file per distinct screen the feature names. The file name is short English kebab-case for that screen (`sign-in.html`, `roles.html`). Do not repeat the feature id or the module code in the file name. Empty, validation, success, error, and confirm states of that screen stay in the same file as frames. Do not write one file per state. A link from one screen to another is an `href` to the sibling file. Each screen file opens with `ds-banner`, then `ds-meta`, then the title, then the frames for that screen. When the step implies them, include concrete list or index, create, edit, delete confirm, detail, empty state, validation, and toast or banner frames with real labels, fields, columns, and sample data. Sample rows continue: a later screen shows the entity an earlier screen created. Each failure or alternate branch of that screen gets its own frame. Fields, operations, and messages come from that feature and, when accepted, from `api_contract.md`. The on-screen error text is the client-safe `message`. The code stays in the `ds-spec` line, which also cites the scenario step. Markup strictly follows the accepted design system: current `ds-*` classes and the current component structure only. A dialog uses `ds-dialog-header`, `ds-dialog-body`, and `ds-dialog-footer` from the kit. Do not set a margin on a field or a cell padding outside `ds-table`. Sample values are labeled as samples and use columns the feature already names. Sketches that omit a named screen, break step order, or collapse distinct surfaces into one generic panel are incomplete and belong in `redraw`.

A screen file links one level deeper than the module hub: `../../features/<id>/feature.md`, `../../module_overview.md`, and `../../../B-design-system/` (and `../../../A-foundation/`, `../../../C-main-layout/` when those files exist). The feature index uses the same depth. The module hub stays at `ui-preview/index.html` and links to `ui-preview/<id>/index.html`.

Review the folder in a browser. Name repo-relative paths under `ui-preview/`; do not run a preview server unless the user asks. To follow links between HTML files, serve the module tree over HTTP locally (optional: `tools/serve_ui_preview.py`). Cursor's built-in HTML preview (`file+.vscode-resource.vscode-cdn.net`) returns not found for a link to another HTML file. Keep every `href` relative to the file that contains it. Do not rewrite a link as a `file://` URL.

When `layout.status` is `accepted`, every post-login file in the folder copies the sidebar and the top bar from `C-main-layout/main-layout.html` and places its frames in the content area. `ds-banner` and `ds-meta` stay above that chrome. Pre-login features do not copy the sidebar. The default pre-login ids are `auth`, `login`, and `password`. A `feature.md` that states the screens are after login is wrapped. A `feature.md` that states they are before login is not. When the layout is `deferred`, each preview page stands alone.

The HTML is a flow preview. `feature.md` remains the spec. A preview that disagrees with the feature is rewritten. A redraw replaces `ui-preview/<id>/` and deletes screen files the feature no longer names. The module hub stays. A redraw does not add the id to `tests.stale`. A business-flow change, including a gap step the user wants added, goes back to A and is not edited into the HTML as a second spec. The next design W adds that id to `ui.stale` and, when `test_scenarios.md` exists, to `tests.stale`.

When the user accepts a design-system change and chooses preview sync on `mod_ds_preview_sync`, **W** resyncs the selected `ui-preview/**/*.html` folders using `design_system.sync_plan` and `design_system.preview_sync_mode` (tiers in `user-question-pack.md` **Sync flow previews**), removes those ids from `ui.delivered`, and clears them from `ui.stale`. The host passes `sync_plan`, `preview_sync_mode`, and `markup_dirty` on the W prompt. Tailwind still pastes `theme.css` into each file, because the browser build rejects a local `@import`. Choosing `skip` marks affected ids `ui.stale` without rewriting HTML; the active module then asks `mod_ui_review`, not `mod_ui_preview`.

## choice_proposal.md

One module. Not a styled document. A writes it only when `platform.ready` is true, the contract, conventions, and the design system are `accepted` or `deferred`, and `choices.resolved` is false. The host stores answers in `choices.accepted`.

```markdown
# Choice proposal

Open: <count or none>

## Module
| ID | Decision | Recommended | Rejected | Why | Features |

## Feature: login
| ID | Decision | Recommended | Rejected | Why |
```

`Open: none` omits both tables. A module row is a parameter of an accepted platform row, or a choice shared by two or more `in_scope` features. A feature row is a choice only that feature needs. No row repeats a required platform ID or a section of `api_contract.md`. A later proposal for a newly added feature lists only new IDs.

## Feature id

The folder name is a short English capability name. It is not a transliteration of the mục 4.1 label.

- Lowercase ASCII kebab-case: `auth`, `login`, `permission`
- One folder per in-scope feature: `features/<id>/feature.md` and `features/<id>/feature_draft.md`. After the test question is accepted, the same folder holds `test_scenarios.md` and, until that file is written, `test_scenarios_draft.md`
- Do not write a flat `features/<id>.md`. Do not transliterate the 4.1 label (`xac-thuc`, `phan-quyen`)
- `scope.features[].name` keeps the 4.1 label. `scope.features[].id` is the English folder name
- The host assigns the id from the glossary below when the label matches. Otherwise it picks a short English name. Two groups in one module do not share an id
- A label that is already English stays kebab-case (`RBAC` → `rbac`)
- Show `name → id` on the scope question and in `## ModuleDesignJob`. The user may correct an id only before that feature's first draft exists
- After `features/<id>/feature_draft.md` or `features/<id>/feature.md` exists, do not rename the id
- A `deferred` feature still has an id and has no folder

| 4.1 group | id |
|----------|-----|
| Xác thực | `auth` |
| Đăng nhập | `login` |
| Phiên | `session` |
| Mật khẩu | `password` |
| Người dùng | `user` |
| Phân quyền | `permission` |
| Vai trò | `role` |
| Giám sát | `audit` |
| Báo cáo | `report` |

## upstream_change_request.md

Written only for `technical_source` or `business_source`. Then stop.

```markdown
# Upstream change request

| Field | Content |
|-------|---------|
| Class | technical_source \| business_source |
| Module | M01 `slug` |
| Finding | <what the draft cannot say without contradicting the source> |
| Change | <file and section> |
| After the change | Resume this job when the source hash changes |
```

`technical_source`: a 4.1 group add, drop, or rename, or a dependency change. The user updates the technical overview (and the business overview first when the group change contradicts mục 3.x).

`business_source`: a new or removed subsystem, or a change to process, roles, or scope. The user updates business discovery, then the technical overview, then resumes this job.
