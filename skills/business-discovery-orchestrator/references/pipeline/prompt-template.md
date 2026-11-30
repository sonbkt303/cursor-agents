# Prompt templates

Copy brief từ **`templates/brd-template.md` §A**.

```text
@business-discovery-orchestrator
Use business-discovery-orchestrator.

Execution mode: interactive
Template: templates/brd-template.md
Score threshold: 75
Output dir: artifacts/business-discovery/<job-id>

(paste §A đã điền)
```

Artifacts: [`artifact-layout.md`](artifact-layout.md), [`artifacts/README.md`](../../../../artifacts/README.md) (`job.yaml` manifest). Gates: [`user-question-pack.md`](user-question-pack.md).

Resume:

```text
Output dir: artifacts/business-discovery/<job-id>
Resume from job.yaml.
```