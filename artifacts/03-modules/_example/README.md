# Sample output — module design

Illustration of the folder tree. Not a running job. Do not run the pipeline against `_example`.

Real deliverables live in `artifacts/03-modules/`, not in this folder. `coding_conventions.md` here is an accepted sample. The open file for a new project is `artifacts/03-modules/coding_conventions.md`.

## Tree

```text
artifacts/03-modules/_example/
  index.yaml                     # platform rows, API contract, convention status, module list
  platform_decisions.md          # keep — project-wide stack
  platform_proposal.md           # temporary — delete when platform_decisions.md is written for review
  api_contract.md                # keep — JSON contract. Review does not score it
  api_contract_proposal.md       # temporary — delete after accept or defer
  coding_conventions.md          # keep — accepted sample. Review does not score it
  coding_convention_proposal.md  # temporary — delete after accept or defer
  design-system/                 # keep — accepted sample for Tailwind CSS 4
    design-system.md
    theme.css
    catalog.html
  M01-auth-rbac/
    job.yaml
    choice_proposal.md           # keep — parameters the user picked before the drafts
    module_overview.md           # keep — module technology
    module_overview_draft.md     # temporary — delete after Writer
    review_report.md             # keep — latest score
    security_report.md           # keep — a feature touches identity or access
    upstream_change_request.md   # only when feedback asks to change a source
    ui-preview/                  # keep — flow HTML for the accepted features
      index.html
      auth.html
      permission.html
    features/
      auth/
        feature.md               # keep
        feature_draft.md         # temporary — delete after Writer
        test_scenarios.md        # only after the test question is accepted. Not in this sample
      permission/
        feature.md               # keep
        feature_draft.md         # temporary — delete after Writer
```

`audit` (Monitoring) is deferred on this job. There is no `features/audit/` folder.

## Where a decision lives

| Question | File |
|----------|------|
| Infra, database, runtime, backend framework, API style, auth, frontend, id, time | `platform_decisions.md` |
| Response fields `error`, `data`, `message`, `detail`; opaque codes (`auth_001`, `common_001`); pagination | `api_contract.md` |
| JWT parameters and claims shared by Authentication and Authorization | `M01-auth-rbac/module_overview.md` section 3 |
| Password hashing, session keys, permission-cache TTL | `features/auth/feature.md` or `features/permission/feature.md` section 5 |
| Tokens, `ds-*` components, and how a screen is composed | `design-system/design-system.md` and `theme.css` |
| Flow of one locked feature | `M01-auth-rbac/ui-preview/<id>.html` |
| Source file names, lint, logging | `coding_conventions.md` |
| Main flow, minor flow, edge case for one locked feature | `features/<id>/test_scenarios.md` after the test question |
