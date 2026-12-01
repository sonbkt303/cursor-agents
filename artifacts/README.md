# Artifacts (repo layout)

Pipeline deliverables are written **on disk** under `artifacts/`, not only in chat.

## Shared convention

```text
artifacts/<pipeline>/
  job.yaml          # manifest — job state (SSoT on resume)
  …                 # role files — fixed names; see each pipeline SSoT
```

| Part | Meaning |
|------|---------|
| `<pipeline>` | Pipeline type (`business-discovery`, …). Do **not** use `planner` for the BRD discovery phase |
| `job.yaml` | A `BusinessDiscoveryJob` record, or the equivalent schema for another pipeline |
| `job_id` (in YAML) | Logical id inside the manifest. Do **not** create a subfolder for it |

One repo / workspace holds **one running job** per pipeline folder. A new job archives or deletes the previous artifacts when the user asks.

Chat still emits `## BusinessDiscoveryJob` / `## Checkpoint` for a quick read. **Resume and automation** read `job.yaml` in `output_dir`.

## Phase: Business discovery

Detail SSoT: [`skills/business-discovery-orchestrator/references/pipeline/artifact-layout.md`](../skills/business-discovery-orchestrator/references/pipeline/artifact-layout.md).

```text
artifacts/business-discovery/
  job.yaml
  domain_context.md
  business_overview_draft.md   # ephemeral — deleted after W (default)
  review_report.md
  business_overview.md
```

Invoke: `@business-discovery-orchestrator` or `@orchestrator` + `Pipeline: BusinessDiscovery`.

## Phase: Technical overview

Detail SSoT: [`skills/technical-overview-orchestrator/references/pipeline/artifact-layout.md`](../skills/technical-overview-orchestrator/references/pipeline/artifact-layout.md).

```text
artifacts/technical-overview/
  job.yaml
  technical_overview_draft.md   # ephemeral — deleted after W (default)
  review_report.md
  decisions.md
  technical_overview.md
```

One flat folder, with no per-project subfolder. Source: `artifacts/business-discovery/business_overview.md` when the discovery job is `completed`.

Invoke: `@technical-overview-orchestrator` or `@orchestrator` + `Pipeline: TechnicalOverview`.

## Phase: Module design

Detail SSoT: [`skills/module-design-orchestrator/references/pipeline/artifact-layout.md`](../skills/module-design-orchestrator/references/pipeline/artifact-layout.md).

```text
artifacts/modules/
  index.yaml
  platform_decisions.md
  coding_conventions.md            # code conventions. The pipeline does not read or score this file
  platform_proposal.md             # only while the platform is not accepted
  M01-auth-rbac/
    job.yaml
    module_overview_draft.md       # ephemeral — deleted after W (default)
    review_report.md
    security_report.md             # when a feature touches identity or access
    module_overview.md
    features/
      auth/                        # English folder
        feature_draft.md           # ephemeral — deleted after W
        feature.md
      permission/                  # only when in_scope
        feature.md
```

One job, one module. Source: `artifacts/technical-overview/technical_overview.md` when that job is `completed`. A deferred feature has no folder. Feature folder names are English ids (`auth`, `permission`), not a transliteration of the section 4.1 group name. Files inside the folder are `feature.md` and `feature_draft.md`.

Filled sample of the tree: [`modules/_example/README.md`](modules/_example/README.md). That is not a running job.

Invoke: `@module-design-orchestrator` or `@orchestrator` + `Pipeline: ModuleDesign`.

## Git

Pipeline folders may contain `.gitkeep` and `README.md`. Job artifacts are usually **not committed**. Add `artifacts/business-discovery/job.yaml` and `artifacts/business-discovery/*.md` to the project `.gitignore` when needed, and keep `README.md` and `_example/`.
