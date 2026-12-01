# artifacts/01-business-discovery

Step 1 of 3. The next folder is `artifacts/02-technical-overview/`, and only after this job is `completed`.

One job = **fixed files** directly in this folder (no subfolder per `job_id`).

Schema and file lifecycle: [`skills/business-discovery-orchestrator/references/pipeline/artifact-layout.md`](../../skills/business-discovery-orchestrator/references/pipeline/artifact-layout.md).

Manifest: **`job.yaml`**, synced after every checkpoint (see [`job-schema.md`](../../skills/business-discovery-orchestrator/references/pipeline/job-schema.md)).

Schema sample: [`_example/job.yaml`](./_example/job.yaml). Do not run the pipeline against `_example`.
