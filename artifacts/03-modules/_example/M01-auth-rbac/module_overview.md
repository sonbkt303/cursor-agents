# M01 — Users and access control

Sample deliverable. A real Writer pastes CSS from `templates/document-style.md`, then section C CSS from `templates/module-overview-template.md`.

<style>
/* ── Report layout ── */
.report-meta { color: #57606a; font-size: 0.95rem; line-height: 1.6; margin: 0 0 1.25rem; }
.report-meta strong { color: #24292f; }
.deadline { color: #cf222e; font-weight: 700; }

/* ── Callouts ── */
.callout { border-left: 4px solid #0969da; background: #f6f8fa; padding: 12px 16px; margin: 1rem 0; border-radius: 0 6px 6px 0; font-size: 0.97rem; line-height: 1.55; }
.callout-success { border-left-color: #1a7f37; background: #f0fff4; }
.callout-warning { border-left-color: #bf8700; background: #fffbeb; }
.callout-danger  { border-left-color: #cf222e; background: #fff5f5; }
.callout-title   { font-weight: 700; margin-bottom: 6px; color: #24292f; }

/* ── Overall conclusion panel ── */
.conclusion-panel {
  border: 1px solid #c6e6c6;
  border-radius: 8px;
  overflow: hidden;
  margin: 1.5rem 0 2rem;
  box-shadow: 0 2px 10px rgba(26, 127, 55, 0.08);
}
.conclusion-header {
  display: flex;
  align-items: center;
  gap: 10px;
  background: linear-gradient(180deg, #1a472a 0%, #216e3a 100%);
  color: #fff;
  padding: 12px 20px;
  font-weight: 700;
  font-size: 0.92rem;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
.conclusion-header::before {
  content: "✓";
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 22px;
  height: 22px;
  background: rgba(255, 255, 255, 0.18);
  border-radius: 50%;
  font-size: 0.78rem;
  flex-shrink: 0;
}
.conclusion-body {
  background: linear-gradient(180deg, #fafffe 0%, #f6fbf7 100%);
  padding: 18px 22px;
}
.conclusion-lead {
  font-size: 1.02rem;
  line-height: 1.55;
  color: #1f2328;
  margin: 0;
}

/* ── Stats tables ── */
.stats-wrap { display: flex; flex-wrap: wrap; gap: 1.5rem; margin: 1rem 0; }
.stats-table { width: auto; font-size: 0.95rem; border-collapse: collapse; }
.stats-table th { background: #f6f8fa; font-weight: 600; text-align: left; padding: 6px 14px; border: 1px solid #d0d7de; }
.stats-table td { padding: 6px 14px; border: 1px solid #d0d7de; text-align: center; }

/* ── Global markdown tables ── */
table { border-collapse: collapse; width: 100%; font-size: 0.92rem; margin: 0.75rem 0; }
th { background: #f6f8fa; font-weight: 600; text-align: left; }
th, td { border: 1px solid #d0d7de; padding: 6px 10px; vertical-align: top; }
code { font-size: 0.88em; background: #eff1f3; padding: 1px 5px; border-radius: 4px; }

/* ── Physical / logical schema tables ── */
.schema-table { width: 100%; border-collapse: collapse; font-size: 0.75rem; line-height: 1.28; margin: 0.25rem 0 0.65rem; }
.schema-table th, .schema-table td { padding: 2px 6px; border: 1px solid #d0d7de; vertical-align: top; }
.schema-table th { background: #f6f8fa; font-weight: 600; font-size: 0.7rem; }
.schema-table code { font-size: 0.9em; padding: 0 2px; }
.schema-table tr:nth-child(even) td { background: #f6f8fa; }

/* ── Summary / impact table ── */
.impact-table { width: 100%; table-layout: fixed; font-size: 0.78rem; line-height: 1.45; border-collapse: collapse; margin: 0.5rem 0 1.5rem; }
.impact-table th { background: #24292f; color: #fff; font-weight: 600; font-size: 0.74rem; text-transform: uppercase; letter-spacing: 0.02em; padding: 8px 6px; border: 1px solid #57606a; vertical-align: bottom; }
.impact-table td { border: 1px solid #d0d7de; padding: 7px 6px; vertical-align: top; word-wrap: break-word; overflow-wrap: anywhere; }
.impact-table tr:nth-child(even) td { background: #f6f8fa; }
.impact-table tr:hover td { background: #eef6ff; }
.impact-table .col-num     { text-align: center; font-weight: 600; color: #57606a; }
.impact-table .col-endpoint code { font-size: 0.76rem; word-break: break-all; }
.impact-table .col-cryptlex { font-size: 0.74rem; color: #424a53; }
.impact-table .col-change  { text-align: center; white-space: nowrap; }
.impact-table .col-tc      { font-size: 0.74rem; }
.impact-table .col-verdict { text-align: center; }
.impact-table .col-code    { text-align: center; }
.impact-table .col-action  { font-size: 0.74rem; }

/* ── Badges & highlights ── */
.verdict { display: inline-block; font-weight: 700; font-size: 0.80rem; padding: 2px 7px; border-radius: 10px; letter-spacing: 0.03em; }
.verdict.pass     { color: #1a7f37; background: #dafbe1; }
.verdict.fail     { color: #cf222e; background: #ffebe9; }
.verdict.skipped  { color: #9a6700; background: #fff8c5; }

.code-update { font-weight: 700; font-size: 0.86rem; }
.code-update.no       { color: #1a7f37; }
.code-update.unlikely { color: #9a6700; }
.code-update.yes      { color: #cf222e; }

.action { font-size: 0.82rem; font-weight: 600; }
.action.none    { color: #57606a; }
.action.manual  { color: #0969da; }
.action.required { color: #9a6700; }
.action.optional { color: #57606a; }

.tag-skip   { color: #9a6700; font-weight: 700; }
.tag-review { color: #0969da; font-weight: 700; }
.tag-ok     { color: #1a7f37; font-weight: 700; }
.note-detail { display: block; margin-top: 4px; font-size: 0.80rem; color: #57606a; line-height: 1.4; }
.em-dash { color: #8c959f; }

h2 { border-bottom: 1px solid #d0d7de; padding-bottom: 0.35em; margin-top: 2em; }
h3 { margin-top: 1.25em; color: #24292f; }
.section-desc { font-size: 0.95rem; color: #57606a; margin: 0 0 10px; line-height: 1.5; }
.change-box { background: #f6f8fa; border: 1px solid #d0d7de; border-radius: 6px; padding: 12px 16px; margin: 10px 0; font-size: 0.95rem; line-height: 1.55; }
.change-box h3 { margin: 0 0 8px; font-size: 1.02rem; }
.change-box .unchanged { margin-top: 10px; padding-top: 8px; border-top: 1px dashed #d0d7de; font-size: 0.90rem; }
.impact-unknown { color: #9a6700; font-weight: 700; }
.impact-ok      { color: #1a7f37; font-weight: 700; }
.impact-break   { color: #cf222e; font-weight: 700; }

.section-header { background: linear-gradient(135deg, #24292f 0%, #424a53 100%); color: #fff; padding: 12px 18px; border-radius: 6px; margin: 2.5rem 0 1.25rem; }
.section-header h2 { color: #fff; border: none; margin: 0; padding: 0; font-size: 1.12rem; letter-spacing: 0.01em; }

/* ── Item cards (generic + test-case alias) ── */
.report-item, .test-case {
  border: 1px solid #b8c5d0;
  border-radius: 8px;
  margin: 2.25rem 0;
  padding: 0 20px 1.5rem;
  background: #fff;
  box-shadow: 0 2px 8px rgba(27, 31, 36, 0.07);
}
.report-item + .report-item, .test-case + .test-case { margin-top: 2.5rem; }
.report-item-title, .test-case-title {
  margin: 0 -20px 1.25rem !important;
  padding: 14px 20px !important;
  background: linear-gradient(180deg, #eef3f7 0%, #e2eaf0 100%);
  color: #1f2328 !important;
  border: none !important;
  border-bottom: 1px solid #c5d0da !important;
  border-left: 5px solid #3d6b8a !important;
  border-radius: 8px 8px 0 0;
  font-size: 1.06rem !important;
  line-height: 1.4;
  letter-spacing: 0.01em;
}
.item-badge, .tc-badge {
  display: inline-block;
  background: #3d6b8a;
  border: 1px solid #2f5570;
  color: #fff;
  padding: 3px 11px;
  border-radius: 4px;
  font-weight: 700;
  margin-right: 12px;
  font-size: 0.85em;
  letter-spacing: 0.05em;
  vertical-align: middle;
  box-shadow: 0 1px 2px rgba(47, 85, 112, 0.25);
}
.report-item h3, .test-case h3 {
  color: #2f3d4a;
  border-bottom: 1px solid #d8e0e8;
  padding-bottom: 0.35em;
  margin-top: 1.5rem;
  font-size: 0.97rem;
}
.report-item h4, .test-case h4 { color: #4a5866; margin-top: 1rem; font-size: 0.92rem; }

.appendix-table { font-size: 0.88rem; table-layout: fixed; width: 100%; }
.appendix-table .col-tc { width: 6%; text-align: center; font-weight: 600; }
.appendix-table .col-verdict { width: 8%; text-align: center; }

/* ── Diagram panels ── */
.diagram-panel {
  border: 1px solid #c5d0da;
  border-radius: 8px;
  background: #fafbfc;
  padding: 16px 12px 8px;
  margin: 0 0 1.25rem;
  overflow-x: auto;
}
.diagram-panel svg {
  max-width: 100%;
  height: auto;
  display: block;
  margin: 0 auto;
}
.diagram-caption {
  font-size: 0.88rem;
  color: #57606a;
  text-align: center;
  margin: 0.75rem 0 0.5rem;
  font-style: italic;
}
.legend-table { width: 100%; font-size: 0.85rem; margin: 0; }
.legend-table td { padding: 4px 8px; border: none; vertical-align: top; }
.legend-table td:first-child { font-weight: 600; white-space: nowrap; width: 1%; color: #24292f; }

/* ── Diagram domain color accents ── */
.diagram-panel--catalog     { background: linear-gradient(180deg, #f8fbff 0%, #fafbfc 100%); border-color: #b6d4fe; border-left: 4px solid #0969da; }
.diagram-panel--blueprint   { background: linear-gradient(180deg, #faf8ff 0%, #fafbfc 100%); border-color: #d4c4f0; border-left: 4px solid #6e40c9; }
.diagram-panel--fulfillment { background: linear-gradient(180deg, #f6fffa 0%, #fafbfc 100%); border-color: #b8e6c8; border-left: 4px solid #1a7f37; }
.diagram-panel--customer    { background: linear-gradient(180deg, #fffcf5 0%, #fafbfc 100%); border-color: #f0d89a; border-left: 4px solid #bf8700; }
.diagram-panel--context     { background: linear-gradient(180deg, #f8fbff 0%, #fffcf5 100%); border-color: #c5d0da; border-left: 4px solid #3d6b8a; }
.diagram-panel--flow        { background: linear-gradient(180deg, #fafbfc 0%, #f6f8fa 100%); border-color: #c5d0da; border-left: 4px solid #424a53; }

.color-key {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 14px;
  margin: 10px 0 0;
  padding: 0;
  list-style: none;
}
.color-key li {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 0.82rem;
  color: #424a53;
}
.color-swatch {
  display: inline-block;
  width: 14px;
  height: 14px;
  border-radius: 3px;
  border: 1px solid rgba(27, 31, 36, 0.15);
  flex-shrink: 0;
}
.color-swatch--catalog     { background: #ddf4ff; border-color: #0969da; }
.color-swatch--blueprint   { background: #e8dfff; border-color: #6e40c9; }
.color-swatch--fulfillment { background: #dafbe1; border-color: #1a7f37; }
.color-swatch--customer    { background: #fff8c5; border-color: #bf8700; }
.color-swatch--cross       { background: repeating-linear-gradient(135deg, #f6f8fa, #f6f8fa 3px, #d0d7de 3px, #d0d7de 4px); border-color: #8c959f; }

.tag-ok, .tag-skip {
  display: inline-block;
  font-size: 0.75rem;
  font-weight: 700;
  padding: 1px 8px;
  border-radius: 10px;
  margin-right: 4px;
}
.tag-ok { background: #dafbe1; color: #1a7f37; border: 1px solid #4ac26b; }
.tag-skip { background: #fff8c5; color: #7d4e00; border: 1px solid #d4a72c; }
</style>

<p class="report-meta">
  <strong>Version:</strong> 0.1 &nbsp;|&nbsp;
  <strong>Status:</strong> Draft — module design &nbsp;|&nbsp;
  <strong>Audience:</strong> Architects, tech leads &nbsp;|&nbsp;
  <strong>Last updated:</strong> 2026-12-01 &nbsp;|&nbsp;
  <strong>Module:</strong> M01 <code>auth-rbac</code>
</p>

## Contents

- [Summary](#summary)
- [1. Scope](#1-scope)
- [2. Boundary](#2-boundary)
- [3. Module decisions](#3-module-decisions)
- [4. Logical data](#4-logical-data)
- [5. Features](#5-features)

## Summary

| Section 4.1 groups | In progress | Deferred | Entities |
|--------------------|-------------|----------|----------|
| 3 | 2 | 1 | 7 |

<div class="conclusion-panel">

This module owns identity, passwords, sessions, roles, and permissions. Other modules ask “does this person have this permission?” and do not store passwords themselves. Monitoring stays deferred: the entity name exists, and there is no table yet.

Platform IDs: `P-infra`, `P-database`, `P-runtime`, `P-backend`, `P-api`, `P-auth`, `P-frontend`, `P-frontend-build`, `P-frontend-style`. Values stay in [`platform_decisions.md`](../A-foundation/platform_decisions.md). JSON envelopes stay in [`api_contract.md`](../A-foundation/api_contract.md).

</div>

## 1. Scope

| Feature | id | Status | Touches identity or access | File |
|---------|----|--------|----------------------------|------|
| Authentication | `auth` | in progress | yes | [`features/auth/feature.md`](features/auth/feature.md) |
| Authorization | `permission` | in progress | yes | [`features/permission/feature.md`](features/permission/feature.md) |
| Monitoring | `audit` | deferred | yes | — |

- Business: `artifacts/01-business-discovery/business_overview.md` section 3.1
- Technical: `artifacts/02-technical-overview/technical_overview.md` section 4.1 of M01
- Platform: [`platform_decisions.md`](../A-foundation/platform_decisions.md)

## 2. Boundary

This module owns sign-in, token issue, password change, role assignment, and permission checks.

This module calls HR to learn whether an employee is still active. The call is not reversed: HR does not read the password tables.

<p class="diagram-caption">Figure 2.1 — M01 boundary</p>

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'fontFamily': 'Segoe UI, system-ui, sans-serif', 'fontSize': '12px', 'primaryTextColor': '#1f2328'}, 'flowchart': {'htmlLabels': true, 'nodeSpacing': 28, 'rankSpacing': 36, 'padding': 8, 'wrappingWidth': 200, 'useMaxWidth': true}, 'sequence': {'useMaxWidth': true, 'wrap': true, 'actorMargin': 36, 'messageMargin': 28}, 'er': {'useMaxWidth': true}}}%%
flowchart LR
  hr[HR] --> auth[Users and access control]
  auth -.-> hr
  order[Orders] --> auth
```

## 3. Module decisions

How this module uses the JWT already accepted on the platform, and the choices shared by Authentication and Authorization.

| ID | Decision | Chosen | Rejected | Why |
|----|----------|--------|----------|-----|
| M01-jwt-alg | Signing algorithm | RS256 | HS256 | Other modules verify the signature with a public key and do not hold the signing secret |
| M01-access-ttl | Access token lifetime | 15 minutes | 8 hours | A leaked token has a short window. Authorization reads the same lifetime |
| M01-refresh-ttl | Refresh token lifetime | 7 days | 30 days | Long enough for a week of shift work. Authentication issues it; Authorization does not reissue it |
| M01-key | Where the signing key lives | Secret manager | A file in the repo | Both features depend on one key pair |
| M01-claims | Claims both sides share | `sub`, `roles` | Packing every permission code into the token | Authorization matches roles. The detailed permission list does not bloat the token |

Password hashing is used only by Authentication, so it lives in [`features/auth/feature.md`](features/auth/feature.md) section 5. The permission-decision cache lifetime is used only by Authorization, so it lives in [`features/permission/feature.md`](features/permission/feature.md) section 5.

## 4. Logical data

<p class="diagram-caption">Figure 4.1 — Logical entities</p>

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'fontFamily': 'Segoe UI, system-ui, sans-serif', 'fontSize': '10px', 'primaryTextColor': '#1f2328'}, 'er': {'useMaxWidth': true, 'fontSize': 10, 'entityPadding': 4, 'minEntityWidth': 72, 'minEntityHeight': 24, 'diagramPadding': 6}}}%%
erDiagram
  USER ||--o| CREDENTIAL : has
  USER ||--o{ REFRESH_TOKEN : has
  USER ||--o{ USER_ROLE : has
  ROLE ||--o{ USER_ROLE : grants
  ROLE ||--o{ ROLE_PERMISSION : has
  PERMISSION ||--o{ ROLE_PERMISSION : named
  USER ||--o{ AUDIT_EVENT : emits
```

`AUDIT_EVENT` on the diagram is a deferred entity. Its attributes are not listed.

<table class="schema-table">
<thead>
<tr><th>Entity</th><th>Owning feature</th><th>Status</th><th>Notes</th></tr>
</thead>
<tbody>
<tr><td>USER</td><td>auth</td><td>in progress</td><td>Sign-in identity</td></tr>
<tr><td>CREDENTIAL</td><td>auth</td><td>in progress</td><td>Hashed password</td></tr>
<tr><td>REFRESH_TOKEN</td><td>auth</td><td>in progress</td><td>Refresh session</td></tr>
<tr><td>ROLE</td><td>permission</td><td>in progress</td><td>Role</td></tr>
<tr><td>PERMISSION</td><td>permission</td><td>in progress</td><td>Permission</td></tr>
<tr><td>USER_ROLE</td><td>permission</td><td>in progress</td><td>Role assignment</td></tr>
<tr><td>ROLE_PERMISSION</td><td>permission</td><td>in progress</td><td>Permission assignment</td></tr>
<tr><td>AUDIT_EVENT (deferred)</td><td>audit</td><td>deferred</td><td>No columns yet, no table yet</td></tr>
</tbody>
</table>

<table class="schema-table">
<thead>
<tr><th>Table</th><th>Owning feature</th><th>Status</th></tr>
</thead>
<tbody>
<tr><td>users</td><td>auth</td><td>in progress</td></tr>
<tr><td>credentials</td><td>auth</td><td>in progress</td></tr>
<tr><td>refresh_tokens</td><td>auth</td><td>in progress</td></tr>
<tr><td>roles</td><td>permission</td><td>in progress</td></tr>
<tr><td>permissions</td><td>permission</td><td>in progress</td></tr>
<tr><td>user_roles</td><td>permission</td><td>in progress</td></tr>
<tr><td>role_permissions</td><td>permission</td><td>in progress</td></tr>
</tbody>
</table>

There is no table for Monitoring.

## 5. Features

<div class="report-item">

**Authentication** — issues identity and a session. Sign-in, password, and session live in one file.

[`features/auth/feature.md`](features/auth/feature.md)

</div>

<div class="report-item">

**Authorization** — assigns roles and answers whether a person may do one thing.

[`features/permission/feature.md`](features/permission/feature.md)

</div>

| Deferred feature | id | File |
|------------------|----|------|
| Monitoring | `audit` | no folder |
