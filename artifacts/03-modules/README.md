# artifacts/03-modules

Step 3 of 3. Requires completed jobs in `artifacts/01-business-discovery/` and `artifacts/02-technical-overview/`. One module per job. The next module is a new job in this same folder.

One job = **one module** in an `Mxx-slug` folder. The index and platform decisions are shared.

Each feature in progress is an English folder: `features/auth/feature.md`, with a draft at `features/auth/feature_draft.md`. A deferred feature has no folder. `coding_conventions.md` is the project-wide code guide. The module-design pipeline does not read or score that file.

Schema and file lifecycle: [`skills/module-design-orchestrator/references/pipeline/artifact-layout.md`](../../skills/module-design-orchestrator/references/pipeline/artifact-layout.md).

Module manifest: **`job.yaml`**, synced after every checkpoint (see [`job-schema.md`](../../skills/module-design-orchestrator/references/pipeline/job-schema.md)).

Filled sample tree: [`_example/README.md`](./_example/README.md). The job schema sample is [`_example/M01-auth-rbac/job.yaml`](./_example/M01-auth-rbac/job.yaml). The index sample is [`_example/index.yaml`](./_example/index.yaml). Do not run the pipeline against `_example`.

Source: `artifacts/02-technical-overview/technical_overview.md` when the technical overview job is `completed`.
