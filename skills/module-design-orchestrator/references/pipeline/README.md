# Module Design Pipeline

Step 3 of 3. Completed technical overview → platform, then the API contract, coding conventions, the UI design system, and the post-login main layout (each can be deferred; the main layout is asked only after the design system is accepted) → one module, chosen features → any open parameters → review (rubric) → module overview + feature designs. After a feature file is locked, the flow preview is accepted or skipped, and only then is the user asked whether to write `test_scenarios.md` when that file is still missing. Later records the ids and asks again when that module is resumed. While the design system is open, only catalog.html and the main layout track edits; after accept, mod_ds_preview_sync asks before feature previews update. A one-off edit script is written under `tools/_scratch/` and deleted in the same turn it succeeds. After an accepted change, the consistency gate lists other locked files that disagree and asks which layers to update. The next module is a new job.

- Runtime: [`../../SKILL.md`](../../SKILL.md)
- Artifacts: [`artifact-layout.md`](artifact-layout.md) · optional `inputs/` · repo [`artifacts/README.md`](../../../../artifacts/README.md)
- Templates: [`templates/module-overview-template.md`](../../../../templates/module-overview-template.md), [`templates/feature-design-template.md`](../../../../templates/feature-design-template.md), [`templates/test-scenarios-template.md`](../../../../templates/test-scenarios-template.md)
- Guide: [`USER-GUIDE.md`](USER-GUIDE.md)
