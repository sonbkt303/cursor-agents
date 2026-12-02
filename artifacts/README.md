# Artifacts (repo layout)

Pipeline deliverables are written **on disk** under `artifacts/`, not only in chat.

Design order: business discovery, then technical overview, then module design. Folder names are numbered so the tree sorts in that order. A later folder is written only after the previous job is `completed`. Finishing one job does not start the next.

```text
artifacts/
  01-business-discovery/    # step 1 — business overview
  02-technical-overview/    # step 2 — module catalog
  03-modules/               # step 3 — one module and its features
```

## Shared convention

```text
artifacts/<pipeline>/
  job.yaml          # manifest — job state (SSoT on resume)
  …                 # role files — fixed names; see each pipeline SSoT
```

| Part | Meaning |
|------|---------|
| `<pipeline>` | Numbered pipeline folder (`01-business-discovery`, `02-technical-overview`, `03-modules`). Do **not** use `planner` for the BRD discovery phase |
| `job.yaml` | A `BusinessDiscoveryJob` record, or the equivalent schema for another pipeline |
| `job_id` (in YAML) | Logical id inside the manifest. Do **not** create a subfolder for it |

One repo / workspace holds **one running job** per pipeline folder. A new job archives or deletes the previous artifacts when the user asks.

Chat still emits `## BusinessDiscoveryJob` / `## Checkpoint` for a quick read. **Resume and automation** read `job.yaml` in `output_dir`.

## Step 1: Business discovery

Detail SSoT: [`skills/business-discovery-orchestrator/references/pipeline/artifact-layout.md`](../skills/business-discovery-orchestrator/references/pipeline/artifact-layout.md).

```text
artifacts/01-business-discovery/
  job.yaml
  domain_context.md
  business_overview_draft.md   # ephemeral — deleted after W (default)
  review_report.md
  business_overview.md
```

Invoke: `@business-discovery-orchestrator` or `@orchestrator` + `Pipeline: BusinessDiscovery`.

## Step 2: Technical overview

Detail SSoT: [`skills/technical-overview-orchestrator/references/pipeline/artifact-layout.md`](../skills/technical-overview-orchestrator/references/pipeline/artifact-layout.md).

```text
artifacts/02-technical-overview/
  job.yaml
  technical_overview_draft.md   # ephemeral — deleted after W (default)
  review_report.md
  decisions.md
  technical_overview.md
```

One flat folder, with no per-project subfolder. Source: `artifacts/01-business-discovery/business_overview.md` when the discovery job is `completed`.

Invoke: `@technical-overview-orchestrator` or `@orchestrator` + `Pipeline: TechnicalOverview`.

## Step 3: Module design

Detail SSoT: [`skills/module-design-orchestrator/references/pipeline/artifact-layout.md`](../skills/module-design-orchestrator/references/pipeline/artifact-layout.md).

```text
artifacts/03-modules/
  index.yaml                       # platform rows, API contract, convention status, module list
  platform_decisions.md
  platform_proposal.md             # only while the stack rows are still being chosen
  api_contract.md                  # review, accepted, or deferred. Review does not score this file
  api_contract_proposal.md         # only while contract sections are still being chosen
  coding_conventions.md            # review, accepted, or deferred. Review does not score this file
  coding_convention_proposal.md    # only while convention sections are still being chosen
  M01-auth-rbac/
    job.yaml
    choice_proposal.md             # open parameters; kept after delivery
    module_overview_draft.md       # ephemeral — deleted after W (default)
    review_report.md
    security_report.md             # when a feature touches identity or access
    module_overview.md
    features/
      auth/                        # English folder
        feature_draft.md           # ephemeral — deleted after W
        feature.md
        test_scenarios.md          # after the user accepts the test question
      permission/                  # only when in_scope
        feature.md
```

One job, one module. Source: `artifacts/02-technical-overview/technical_overview.md` when that job is `completed`. A deferred feature has no folder. Feature folder names are English ids (`auth`, `permission`), not a transliteration of the section 4.1 group name. Design files inside the folder are `feature.md` and `feature_draft.md`. `test_scenarios.md` is added after the user accepts the test question.

Filled sample of the tree: [`03-modules/_example/README.md`](03-modules/_example/README.md). That is not a running job.

Invoke: `@module-design-orchestrator` or `@orchestrator` + `Pipeline: ModuleDesign`.

## Git

Pipeline folders may contain `.gitkeep` and `README.md`. Job artifacts are usually **not committed**. Add `artifacts/01-business-discovery/job.yaml` and `artifacts/01-business-discovery/*.md` to the project `.gitignore` when needed, and keep `README.md` and `_example/`.
