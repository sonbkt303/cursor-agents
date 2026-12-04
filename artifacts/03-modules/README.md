# artifacts/03-modules

Step 3 of 3. Requires completed jobs in `artifacts/01-business-discovery/` and `artifacts/02-technical-overview/`. One module per job. The next module is a new job in this same folder.

One job = **one module** in an `Mxx-slug` folder. Shared gates, reused by later modules, are `A-foundation/` (platform, API contract, coding conventions), `B-design-system/`, and `C-main-layout/`. Any gate can be deferred. The main layout is asked only after the design system is accepted. `security.verdict` is stored on the module `job.yaml`.

Schema and file lifecycle: [`skills/module-design-orchestrator/references/pipeline/artifact-layout.md`](../../skills/module-design-orchestrator/references/pipeline/artifact-layout.md).

Module manifest: **`job.yaml`**, synced after every checkpoint (see [`job-schema.md`](../../skills/module-design-orchestrator/references/pipeline/job-schema.md)).

Filled sample tree: [`_example/README.md`](./_example/README.md). The job schema sample is [`_example/M01-auth-rbac/job.yaml`](./_example/M01-auth-rbac/job.yaml). The index sample is [`_example/index.yaml`](./_example/index.yaml). Do not run the pipeline against `_example`.

Source: `artifacts/02-technical-overview/technical_overview.md` when the technical overview job is `completed`. Optional `inputs/` holds user documents for one module, or for every module under `artifacts/03-modules/inputs/`. `tools/extract_inputs.py` renames each file to snake_case and writes the working markdown.
