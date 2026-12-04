# Role boundary

An agent file describes a specialty: how to research, analyze, decompose, review, challenge, secure, or write. It does not own the shape of a deliverable document.

The pipeline chooses that shape. The orchestrator names it in the delegation prompt. The agent reads that file and fills it.

## What stays in the agent

- The questions the specialty must answer
- Evidence rules, forbidden moves, and handoff checks
- How to treat a retry (`Re-review Criteria`)

## What stays out of the agent

- Section trees, headings, and table columns of a customer or styled document
- Locale wording and sample prose in one language
- CSS, HTML chrome, and diagram wrappers

Those live in `templates/`. The delegation line `Template:` selects the file. A default path written in an agent applies only when the prompt names no file. A path in the prompt wins.

## Two kinds of output

**Styled document** (business overview, technical overview, architecture write-up, task breakdown). The producing agent writes raw content into the assigned template's skeleton. `writer-agent` applies CSS and the final layout. The producer does not paste a second skeleton into the role file.

**Working artifact** (draft envelope, domain context, review report, challenge report, security assessment, requirements spec, architecture decision). The section list lives in the pipeline `role-output-contract.md` when a pipeline defines one. A specialty report with no pipeline contract keeps its field list in the agent, under **Specialty report**. That list is the role's product. It is not a document template. If a prompt assigns `templates/…`, that template replaces the field list for that run.

Draft-only blocks (draft meta, traceability, retry notes) belong to the working artifact. Writer does not copy them into the styled file.

## Locale

Follow `job.locale`. Headings come from the template or the output contract for that locale. Do not keep a Vietnamese sample in the agent and translate it at runtime.

## Scratch scripts

A script written only to apply one edit in the current turn goes under `tools/_scratch/`. Delete that script, and the `__pycache__` or `.pyc` it created, in the same turn it exits successfully. A failed script stays there until the corrected run succeeds, then delete it the same way.

Leave every file that already existed at the start of the turn. `tools/serve_ui_preview.py`, `tools/convert_md_to_docx.py`, `tools/extract_inputs.py`, `scripts/setup.ps1`, `scripts/setup.sh`, and every file under `artifacts/` stay. A script a later run will call gets a stable name directly under `tools/`. When reuse is unclear, ask before keeping it or placing it outside `tools/_scratch/`.

Module design states the same rule in `skills/module-design-orchestrator/references/pipeline/artifact-layout.md`, section Scratch scripts.

## When the prompt and the agent disagree

The delegation prompt's `Template:` or `Output contract:` wins. Stop and say so when the assigned template contradicts a forbidden action of the specialty (for example a template that adds a subsystem the business overview does not list). Do not silently reshape the template.
