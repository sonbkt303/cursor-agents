# Sample output — module design

Illustration of the folder tree. Not a running job. Do not run the pipeline against `_example`.

Real deliverables live in `artifacts/03-modules/`, not in this folder. `coding_conventions.md` here is a filled sample. The blank file for implementers is `artifacts/03-modules/coding_conventions.md`.

## Tree

```text
artifacts/03-modules/_example/
  index.yaml
  platform_decisions.md          # keep — project-wide contract
  coding_conventions.md          # keep — the pipeline does not read it
  platform_proposal.md           # temporary — delete after the user accepts the four rows
  M01-auth-rbac/
    job.yaml
    choice_proposal.md           # keep — parameters the user picked before the drafts
    module_overview.md           # keep — module technology
    module_overview_draft.md     # temporary — delete after Writer
    review_report.md             # keep — latest score
    security_report.md           # keep — a feature touches identity or access
    upstream_change_request.md   # only when feedback asks to change a source
    features/
      auth/
        feature.md               # keep
        feature_draft.md         # temporary — delete after Writer
      permission/
        feature.md               # keep
        feature_draft.md         # temporary — delete after Writer
```

`audit` (Monitoring) is deferred on this job. There is no `features/audit/` folder.

## Where a decision lives

| Question | File |
|----------|------|
| Runtime, database, API style, auth mechanism, id, time, errors, pagination | `platform_decisions.md` |
| JWT parameters and claims shared by Authentication and Authorization | `M01-auth-rbac/module_overview.md` section 3 |
| Password hashing, session keys, permission-cache TTL | `features/auth/feature.md` or `features/permission/feature.md` section 5 |
| Source file names, lint, logging | `coding_conventions.md` |
