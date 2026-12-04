# Sample output — module design

Illustration of the folder tree. Not a running job. Do not run the pipeline against `_example`.

Files here are an accepted sample. A running job writes the same names under `artifacts/03-modules/` when each gate is accepted.

## Tree

```text
artifacts/03-modules/_example/
  index.yaml                     # platform rows, API contract, convention status, module list
  A-foundation/
    platform_decisions.md        # keep — project-wide stack
    platform_proposal.md         # sample of the temporary file. A running job deletes it when the stack is confirmed
    api_contract.md              # keep — JSON contract. Review does not score it
    api_contract_proposal.md     # sample of the temporary file. A running job deletes it when the contract is accepted or deferred
    coding_conventions.md        # keep — accepted sample. Review does not score it
    coding_convention_proposal.md # sample of the temporary file. A running job deletes it when conventions are accepted or deferred
  B-design-system/           # keep — accepted sample for Tailwind CSS 4
    design-system.md
    theme.css
    catalog.html
  C-main-layout/                # keep — accepted post-login contextual mock
    main_layout_proposal.md      # sample of the temporary file. A running job deletes it when the layout is accepted or deferred
    main-layout.md
    main-layout.html
  M01-auth-rbac/
    inputs/                      # optional user documents. manifest.yaml is generated
      manifest.yaml
      sign_in_rules.docx         # original, snake_case
      sign_in_rules.md           # extracted from that original
      notes.md                   # already markdown
    job.yaml                     # security.verdict is on this file. No security_report.md
    choice_proposal.md           # keep — parameters the user picked before the drafts
    module_overview.md           # keep — module technology
    module_overview_draft.md     # temporary — delete after Writer
    review_report.md             # keep — latest score
    upstream_change_request.md   # only when feedback asks to change a source
    ui-preview/                  # keep — flow HTML for the accepted features
      index.html
      auth/                      # one folder per feature
        index.html
        sign-in.html             # one file per screen
      permission/
        index.html
        roles.html
    features/
      auth/
        feature.md               # keep
        feature_draft.md         # temporary — delete after Writer
        test_scenarios.md        # last, after the preview is accepted or skipped. Not in this sample
      permission/
        feature.md               # keep
        feature_draft.md         # temporary — delete after Writer
```

`audit` (Monitoring) is deferred on this job. There is no `features/audit/` folder.

## Where a decision lives

| Question | File |
|----------|------|
| Infra, database, runtime, backend framework, API style, auth, frontend, id, time | `A-foundation/platform_decisions.md` |
| Response fields `error`, `data`, `message`, `detail`; opaque codes (`auth_001`, `common_001`); pagination | `A-foundation/api_contract.md` |
| JWT parameters and claims shared by Authentication and Authorization | `M01-auth-rbac/module_overview.md` section 3 |
| Password hashing, session keys, permission-cache TTL | `features/auth/feature.md` or `features/permission/feature.md` section 5 |
| Extra field notes for this module | `M01-auth-rbac/inputs/` working markdown. The original stays beside it |
| Tokens, `ds-*` components, and how a screen is composed | `B-design-system/design-system.md` and `theme.css` |
| Post-login sidebar, top bar, and sample context | `C-main-layout/main-layout.html` |
| Flow of one locked feature | `M01-auth-rbac/ui-preview/<id>/` |

## Opening the flow preview

Links between screens are relative (`sign-in.html`, `../index.html`, `../permission/index.html`). Cursor's built-in HTML preview returns not found for those files. Open `M01-auth-rbac/ui-preview/index.html` or `ui-preview/auth/index.html` in a browser, or serve the module folder over HTTP when you need to follow links (optional helper from the repo root:

```text
python tools/serve_ui_preview.py artifacts/03-modules/_example/M01-auth-rbac/ui-preview
```

Then open the printed `http://127.0.0.1:8765/...` URL. `auth/index.html` then opens Sign-in, Password, Sessions, M01 flows, and Authorization.
| Source file names, lint, logging | `A-foundation/coding_conventions.md` |
| Main flow, minor flow, edge case for one locked feature | `features/<id>/test_scenarios.md` after the preview is accepted or skipped |
