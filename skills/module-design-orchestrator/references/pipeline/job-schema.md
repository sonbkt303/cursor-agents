# ModuleDesignJob Schema

Runtime source of truth: [`../../SKILL.md`](../../SKILL.md).

Artifacts: [`artifact-layout.md`](artifact-layout.md). Interactive protocol: [`interactive-mode.md`](interactive-mode.md).

## Emit contract

1. **When**: After the scope gate, except `single-role` (the job already exists). Platform and conventions finish first and do not emit this job.
2. **Where (chat)**: Fenced YAML under heading `## ModuleDesignJob`.
3. **Where (disk)**: Same YAML at `artifacts.job`. Create `output_dir` if needed. Update the module row on `artifacts/03-modules/index.yaml` in the same turn.
4. **Gate**: No design body in chat until the job is emitted, `platform.ready` is true, conventions are `accepted` or `deferred`, `scope.resolved` is true, and `choices.resolved` is true. A platform turn emits only `platform_proposal.md`. The host writes `platform_decisions.md`. A convention turn emits only `coding_convention_proposal.md`. The host writes `coding_conventions.md`. A choices turn emits only `choice_proposal.md`.

## Disk sync contract

After **every** `## Checkpoint`, rewrite `index.yaml`. Once the module job exists, also rewrite `job.yaml` (full job, not a one-field patch).

| Event | Minimum update |
|-------|----------------|
| Platform proposal written | `index.yaml` `platform.rows` stay `open` |
| Platform row answered | That row `pending`, or `open` with `rounds` incremented on **Other** |
| Platform review copy written | `platform_decisions.md` bullets. Rows stay `pending`. `ready` stays false. Delete `platform_proposal.md` |
| Platform review edit | That bullet and its `chosen` value. Increment `platform.review_rounds` |
| Platform confirmed | `platform.ready: true`, four rows `accepted` |
| Convention proposal written | `conventions.status` stays `open` |
| Convention review copy written | `coding_conventions.md` with `Status: open`. Sections stay `pending`. Delete `coding_convention_proposal.md` |
| Convention review edit | That section only. Increment `conventions.review_rounds` |
| Conventions accepted or deferred | `conventions.status`, and `coding_conventions.md` |
| Scope answered | Full job + `source.*` hashes + `scope.features` + `scope.note` |
| Choice proposal written | `interactive.next_role` → `user_choices`, or `A` when `Open: none` |
| Choices answered | `choices.resolved: true`, `choices.accepted`, `choices.for_features` |
| Hash mismatch | `status: stale`, `stale.changed_features`, `stale.is_stale: true` |
| A done | `interactive.*` |
| V done | `review.*`, `interactive.next_role` → `S` or `user_review` |
| S done | `security.*` |
| User gate | `user_gate.*`, `status` → `approved_for_write` when writer is approved |
| Design feedback | `user_gate.feedback_class: design`, `retry.architecture: 0`, `status: draft` |
| Source feedback | `user_gate.feedback_class`, `status: blocked_on_source` |
| W design done | `status: tests` and `interactive.next_role: user_tests` when a test candidate remains; otherwise `status: completed` and `interactive.next_role: done` |
| Test question | `tests.selected` or `tests.skipped`. Skip with no candidate left sets `status: completed` |
| Test draft written | `tests.status: review`, `interactive.next_role: user_test_review` |
| Test file written | `tests.delivered`, drop those ids from `tests.stale`. `status: completed` when no candidate remains |
| Retry / abort | `retry.*`, `status` |

**Resume:** `artifacts/03-modules` reads `index.yaml` and continues at the first open project gate. A module `output_dir` reads that `job.yaml`. Recompute both source hashes. Do not reset the manifest unless the user starts a new module job. If platform is not ready, return to the platform gate before choices or drafts. If conventions are `open`, run that gate before choices or drafts. When `status` is `tests`, continue at `interactive.next_role` and do not return to A.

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

status: draft  # draft | blocked | stale | platform | approved_for_write | tests | completed | aborted | blocked_on_source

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
  module:
    id: M01
    name: "<subsystem name>"
    slug: auth-rbac
    section: "4.1.n"

platform:
  ready: false  # copy of index.yaml. True when P-runtime, P-database, P-api, P-auth are accepted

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
  platform_decisions: "artifacts/03-modules/platform_decisions.md"
  platform_proposal: "artifacts/03-modules/platform_proposal.md"
  choice_proposal: "artifacts/03-modules/M01-auth-rbac/choice_proposal.md"
  module_overview_draft: "artifacts/03-modules/M01-auth-rbac/module_overview_draft.md"
  module_overview: "artifacts/03-modules/M01-auth-rbac/module_overview.md"
  review_report: "artifacts/03-modules/M01-auth-rbac/review_report.md"
  security_report: "artifacts/03-modules/M01-auth-rbac/security_report.md"
  upstream_change_request: "artifacts/03-modules/M01-auth-rbac/upstream_change_request.md"
  features:
    - id: auth
      draft: "artifacts/03-modules/M01-auth-rbac/features/auth/feature_draft.md"
      final: "artifacts/03-modules/M01-auth-rbac/features/auth/feature.md"
      test_draft: "artifacts/03-modules/M01-auth-rbac/features/auth/test_scenarios_draft.md"
      test_final: "artifacts/03-modules/M01-auth-rbac/features/auth/test_scenarios.md"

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

tests:
  status: open  # open | drafting | review | skipped | completed
  skipped: []    # in_scope ids the user chose not to write
  selected: []   # ids being written this round
  delivered: []  # ids whose test_scenarios.md was written by this gate
  stale: []      # ids whose feature.md changed after a test file existed
  review_rounds: 0  # edits of the test draft. max 3

retry:
  architecture: 0  # consecutive review or security FAILs; design feedback resets to 0
  max_per_role: 2

interactive:
  next_role: platform  # platform | user_platform | user_platform_review | user_platform_next | conventions | user_conventions | user_conventions_review | user_scope | user_choices | A | V | S | user_review | W | user_tests | test_draft | user_test_review | test_write | done | blocked_on_source
  completed_roles: []
```

## Status transitions

```text
(no job) → platform (four platform bullets are not confirmed)
platform → conventions (user confirmed platform_decisions.md, chose to define conventions, and conventions are open)
conventions → (no job) scope (user confirmed or deferred coding_conventions.md)
(no job) → draft (scope resolved)
draft → platform (Adjust platform, or a resume whose four bullets are not confirmed)
platform → draft (user confirmed the new platform file and this module job already exists)
draft → conventions (accepted conventions were cleared by Adjust platform, after the new platform file is confirmed)
draft → draft (choice proposal answered, or Open: none)
draft → stale (business or technical hash changed)
stale → draft (A started on the delta)
draft → approved_for_write (module gate PASS/notes + user approve)
approved_for_write → tests (design finals exist and a test candidate remains)
approved_for_write → completed (design finals exist and no test candidate remains)
tests → completed (the user skips the candidates, or every selected test file is written and no candidate remains)
tests → tests (the test draft is written, or the user asks to revise it)
completed → tests (resume finds an in-scope feature with no test_scenarios.md that is not in tests.skipped)
draft → blocked_on_source (feedback class is technical_source or business_source)
blocked_on_source → stale (a source hash changed and the user said resume)
* → aborted
```

## index.yaml

Project gates live on this file. `modules` has one row per module. The host updates that row's `status` to match the job.

```yaml
project_name: "<same as the jobs>"
customer_name: "<same as the jobs>"
blocked_on_source: false
platform:
  ready: false
  review_rounds: 0   # edits of platform_decisions.md. max 3. Not the per-row rounds
  rows:
    P-runtime: { status: open, chosen: "", rejected: "", rounds: 0 }    # open | pending | accepted. rounds max 3
    P-database: { status: open, chosen: "", rejected: "", rounds: 0 }
    P-api: { status: open, chosen: "", rejected: "", rounds: 0 }
    P-auth: { status: open, chosen: "", rejected: "", rounds: 0 }
conventions:
  status: open   # open | accepted | deferred
  review_rounds: 0   # edits of coding_conventions.md. max 3
  sections:
    naming: { status: open, rounds: 0 }             # open | pending | accepted
    source_tree: { status: open, rounds: 0 }
    errors_logs_tests: { status: open, rounds: 0 }
modules:
  - id: M01
    slug: auth-rbac
    name: "Người dùng và Phân quyền"
    path: artifacts/03-modules/M01-auth-rbac
    status: draft
```

`platform.ready` and `conventions.status` on the index are the project source of truth. A module job copies `platform.ready`. A row `rounds` increments only when the user sends **Other** on that row and A rewrites that section of the proposal. `review_rounds` increments only when the host writes a valid edit to the review file.

A missing `conventions` key is `open`, unless `coding_conventions.md` already says `Status: accepted` or `Status: deferred`. A missing `platform` key is `open` unless `platform_decisions.md` already contains the four required IDs. Do not require a Status column. An older table that still contains those four IDs counts as locked until the next platform review rewrites it as bullets.

## platform_decisions.md

System-wide. Survives every module job. A and W read it. The host writes it. A does not. The file is the locked contract once `platform.ready` is true. Until then it is the review copy: the four bullets exist, the rows stay `pending`, and `ready` stays false.

Rejected options, status, and dates stay on `index.yaml` and in `platform_proposal.md`. They are not fields of this file.

Language: the whole file is English. Headings, the intro, labels, and the technology after each colon stay English even when `locale` is `vi`. Chat questions and `## Tóm tắt` still follow `locale`. Do not translate this file into Vietnamese.

```markdown
# Platform decisions

Shared contract for every module. One technology per item. Runtime and database include a major version. Naming and source layout are not in this file.

- **P-runtime** — Runtime: Node.js 22
- **P-database** — Database: PostgreSQL 16
- **P-api** — API: REST JSON
- **P-auth** — Auth: JWT
```

Rules for every bullet:

- Exactly these four IDs, in this order, one bullet each, until an integration bullet is added later.
- The text after the colon is one technology, in English. No `or`, no Vietnamese wording, no `TBD`, no `latest`.
- `P-runtime` and `P-database` include a major version (`Node.js 22`, `PostgreSQL 16`). A name alone is not valid.
- `P-api` and `P-auth` include a version only when the mechanism has one (`OAuth 2.1`). `REST JSON` and `JWT` need none.
- A constraint is a nested bullet under that ID. Do not put naming, source tree, or tests here.

`platform.ready` becomes true only when the user confirms this file. Later jobs reuse the four bullets. A new engine is a new proposal the user must confirm. It replaces that bullet. `Adjust platform` sets `ready` false, sets `review_rounds` to 0, sets the four rows back to `open`, deletes this file, clears `choices.accepted`, and sets `choices.resolved` false. When conventions were `accepted`, set `conventions.status` back to `open` after the new file is confirmed. A `deferred` convention stays deferred.

Optional integration bullets, one at a time, only after the user accepts that bullet. Same shape. They sit below the four required bullets. They do not change `platform.ready`.

| ID | Label | When to add |
|----|-------|-------------|
| P-id | Id | Every module uses the same identifier type |
| P-time | Time | Every module uses the same time standard |
| P-error | Error | Every API uses the same error envelope |
| P-pagination | Pagination | Every list API paginates the same way |

## coding_conventions.md

Project-wide. Not a platform bullet. The host writes it when every convention section is `pending`, with `Status: open`, and deletes the proposal. `conventions.status` stays `open` until the user confirms the file. Review does not score it. A design turn does not copy it into a feature.

Language: the whole file is English, including section headings and the practices copied from the proposal. This does not follow `locale`. `Status` stays one of `open`, `accepted`, or `deferred`.

```markdown
# Coding conventions

Status: open | accepted | deferred

Guide for implementers. Follows the locked platform bullets. Describes how to write code.

## Naming

## Source tree

## Errors, logs, tests
```

`Status: deferred` does not block scope or design. `Conventions: resume` sets the index back to `open` and A writes a new proposal.

## coding_convention_proposal.md

Temporary. A writes it only when `platform.ready` is true and `conventions.status` is `open` and `coding_conventions.md` is not already the review copy. Not a styled document. Sections, in order: Naming, Source tree, Errors logs tests. Each section has `Status`, one recommended practice, one rejected practice, and why. The practices follow the locked platform bullets. The file does not choose runtime, database, API style, or the auth mechanism. The host deletes it when the review copy of `coding_conventions.md` is written.

## choice_proposal.md

One module. Not a styled document. A writes it only when `platform.ready` is true and `choices.resolved` is false. The host stores answers in `choices.accepted`.

```markdown
# Choice proposal

Open: <count or none>

## Module
| ID | Decision | Recommended | Rejected | Why | Features |

## Feature: login
| ID | Decision | Recommended | Rejected | Why |
```

`Open: none` omits both tables. A module row is a parameter of an accepted platform row, or a choice shared by two or more `in_scope` features. A feature row is a choice only that feature needs. No row repeats `P-runtime`, `P-database`, `P-api`, or `P-auth`. A later proposal for a newly added feature lists only new IDs.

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
