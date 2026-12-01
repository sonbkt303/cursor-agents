# ModuleDesignJob Schema

Runtime source of truth: [`../../SKILL.md`](../../SKILL.md).

Artifacts: [`artifact-layout.md`](artifact-layout.md). Interactive protocol: [`interactive-mode.md`](interactive-mode.md).

## Emit contract

1. **When**: After the scope gate, except `single-role` (the job already exists).
2. **Where (chat)**: Fenced YAML under heading `## ModuleDesignJob`.
3. **Where (disk)**: Same YAML at `artifacts.job`. Create `output_dir` if needed. Update `artifacts/03-modules/index.yaml` in the same turn.
4. **Gate**: No design body in chat until the job is emitted, `scope.resolved` is true, platform rows are accepted, and `choices.resolved` is true. A platform turn emits only `platform_proposal.md`. A choices turn emits only `choice_proposal.md`.

## Disk sync contract

After **every** `## Checkpoint`, rewrite `job.yaml` (full job, not a one-field patch) and the matching `index.yaml` status row.

| Event | Minimum update |
|-------|----------------|
| Scope answered | Full job + `source.*` hashes + `scope.features` |
| Platform accepted | `platform.ready: true` |
| Choice proposal written | `interactive.next_role` → `user_choices`, or `A` when `Open: none` |
| Choices answered | `choices.resolved: true`, `choices.accepted`, `choices.for_features` |
| Hash mismatch | `status: stale`, `stale.changed_features`, `stale.is_stale: true` |
| A done | `interactive.*` |
| V done | `review.*`, `interactive.next_role` → `S` or `user_review` |
| S done | `security.*` |
| User gate | `user_gate.*`, `status` → `approved_for_write` when writer is approved |
| Design feedback | `user_gate.feedback_class: design`, `retry.architecture: 0`, `status: draft` |
| Source feedback | `user_gate.feedback_class`, `status: blocked_on_source` |
| W done | `status: completed`, `interactive.next_role: done` |
| Retry / abort | `retry.*`, `status` |

**Resume:** Read `output_dir/job.yaml`. Recompute both source hashes. Do not reset the manifest unless the user starts a new module job.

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

status: draft  # draft | blocked | stale | platform | approved_for_write | completed | aborted | blocked_on_source

output_dir: "artifacts/03-modules/M01-auth-rbac"
template_module: "templates/module-overview-template.md"
template_feature: "templates/feature-design-template.md"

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
  ready: false  # true when P-runtime, P-database, P-api, P-auth are accepted
  proposal_rounds: 0  # max 2

choices:
  resolved: false  # true after the user answers, or when the proposal says Open: none
  for_features: []  # in_scope ids this gate already covered
  proposal: "artifacts/03-modules/M01-auth-rbac/choice_proposal.md"
  accepted: []  # { id, layer, feature_id, decision, chosen, rejected, status }

scope:
  resolved: false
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

retry:
  architecture: 0  # consecutive review or security FAILs; design feedback resets to 0
  max_per_role: 2

interactive:
  next_role: user_scope  # user_scope | platform | user_choices | A | V | S | user_review | W | done | blocked_on_source
  completed_roles: []
```

## Status transitions

```text
(no job) → draft (scope resolved)
draft → platform (four platform rows are not all accepted)
platform → draft (user accepted the proposal)
draft → draft (choice proposal answered, or Open: none)
draft → stale (business or technical hash changed)
stale → draft (A started on the delta)
draft → approved_for_write (module gate PASS/notes + user approve)
approved_for_write → completed (finals delivered)
draft → blocked_on_source (feedback class is technical_source or business_source)
blocked_on_source → stale (a source hash changed and the user said resume)
* → aborted
```

## index.yaml

One row per module. The host updates `status` to match the job.

```yaml
project_name: "<same as the jobs>"
customer_name: "<same as the jobs>"
modules:
  - id: M01
    slug: auth-rbac
    name: "Người dùng và Phân quyền"
    path: artifacts/03-modules/M01-auth-rbac
    status: draft
```

## platform_decisions.md

System-wide. Survives every module job. A and W read it. Only the host appends an accepted row, and only after the user accepts the proposal.

```markdown
# Platform decisions

| ID | Area | Chosen | Rejected | Status | Date |
|----|------|--------|----------|--------|------|
| P-runtime | runtime | | | accepted | YYYY-MM-DD |
| P-database | database | | | accepted | YYYY-MM-DD |
| P-api | api | | | accepted | YYYY-MM-DD |
| P-auth | auth | | | accepted | YYYY-MM-DD |
```

`platform.ready` is true only when those four IDs exist and each Status is `accepted`. Later jobs reuse them. A new engine is a new proposal the user must accept; it replaces the row instead of adding a second accepted engine. `Adjust platform` clears `choices.accepted` and sets `choices.resolved` false, because those parameters hang off the mechanism.

Optional integration rows, one at a time, only after the user accepts that row. They do not change `platform.ready`.

| ID | Area | When to add |
|----|------|-------------|
| P-id | id | Every module uses the same identifier type |
| P-time | time | Every module uses the same time standard |
| P-error | error | Every API uses the same error envelope |
| P-pagination | pagination | Every list API paginates the same way |

Coding conventions are not rows here. They live in `artifacts/03-modules/coding_conventions.md`. This pipeline does not read, write, or score that file.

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
- One folder per in-scope feature: `features/<id>/feature.md` and `features/<id>/feature_draft.md`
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
