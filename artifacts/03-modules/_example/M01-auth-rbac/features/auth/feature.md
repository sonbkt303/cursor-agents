# M01 — Authentication

Sample feature deliverable. A real Writer pastes CSS from `templates/document-style.md`. This file is `features/auth/feature.md`.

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
</style>

<p class="report-meta">
  <strong>Version:</strong> 0.1 &nbsp;|&nbsp;
  <strong>Status:</strong> Draft — feature design &nbsp;|&nbsp;
  <strong>Audience:</strong> Tech leads, implementers &nbsp;|&nbsp;
  <strong>Last updated:</strong> 2026-12-01 &nbsp;|&nbsp;
  <strong>Module:</strong> M01 <code>auth-rbac</code> &nbsp;|&nbsp;
  <strong>Feature:</strong> <code>auth</code>
</p>

## Contents

- [Summary](#summary)
- [1. Source](#1-source)
- [2. Flow](#2-flow)
- [3. Contract](#3-contract)
- [4. Physical data](#4-physical-data)
- [5. Feature decisions](#5-feature-decisions)
- [6. Operations](#6-operations)

## Summary

<div class="conclusion-panel">

This feature authenticates a person and issues a token pair. It does not assign roles and does not answer “is this allowed?” — that belongs to [`../permission/feature.md`](../permission/feature.md). It does not write a monitoring log — that group is deferred.

</div>

## 1. Source

One section 4.1 group: Authentication. Module overview: [`../module_overview.md`](../module_overview.md). Technical source: section 4.1 of M01.

| Node in the group | Work |
|-------------------|------|
| Sign-in | Accept an identifier and a password, then issue access and refresh tokens |
| Password | Change the password when the current password is known |
| Session | Revoke a refresh token |

## 2. Flow

<p class="diagram-caption">Figure 2.1 — Sign-in</p>

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'fontFamily': 'Segoe UI, system-ui, sans-serif', 'fontSize': '12px', 'primaryTextColor': '#1f2328'}, 'flowchart': {'htmlLabels': true, 'nodeSpacing': 28, 'rankSpacing': 36, 'padding': 8, 'wrappingWidth': 200, 'useMaxWidth': true}, 'sequence': {'useMaxWidth': true, 'wrap': true, 'actorMargin': 36, 'messageMargin': 28}, 'er': {'useMaxWidth': true}}}%%
sequenceDiagram
  participant Client
  participant Auth
  participant Db
  Client->>Auth: identifier + password
  Auth->>Db: read users and credentials
  Auth-->>Client: access token and refresh token
```

Wrong password: return `auth_001`. The same code is returned when the identifier does not exist. `message` and `detail` do not say which case it was. Five failures in fifteen minutes lock sign-in for that identifier.

## 3. Contract

| Operation | Caller | Input | Output |
|-----------|--------|-------|--------|
| `POST /sessions` | User application | identifier, password | access token, refresh token |
| `POST /sessions/refresh` | User application | refresh token | access token, new refresh token |
| `DELETE /sessions/{id}` | Session owner | session id | no body |
| `POST /password` | Account owner | current password, new password | no body |

| Event | When emitted | Receiver |
|-------|--------------|----------|
| `auth.session.revoked` | A refresh token is revoked | Authorization, so it drops the decision cache for that `sub` |

## 4. Physical data

<p class="diagram-caption">Figure 4.1 — Authentication tables</p>

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'fontFamily': 'Segoe UI, system-ui, sans-serif', 'fontSize': '10px', 'primaryTextColor': '#1f2328'}, 'er': {'useMaxWidth': true, 'fontSize': 10, 'entityPadding': 4, 'minEntityWidth': 72, 'minEntityHeight': 24, 'diagramPadding': 6}}}%%
erDiagram
  users {
    uuid id PK
    text login UK
    timestamptz disabled_at
  }
  credentials {
    uuid user_id PK, FK
    text password_hash
  }
  refresh_tokens {
    uuid id PK
    uuid user_id FK
    timestamptz expires_at
    timestamptz revoked_at
  }
  users ||--|| credentials : has
  users ||--o{ refresh_tokens : has
```

<table class="schema-table">
<thead>
<tr><th>Table</th><th>Column</th><th>Type</th><th>Key</th><th>Nullable</th><th>Notes</th></tr>
</thead>
<tbody>
<tr><td>users</td><td>id</td><td>uuid</td><td>PK</td><td>no</td><td>P-id, UUID v7</td></tr>
<tr><td>users</td><td>login</td><td>text</td><td>UK</td><td>no</td><td>Sign-in identifier</td></tr>
<tr><td>users</td><td>disabled_at</td><td>timestamptz</td><td></td><td>yes</td><td>When set, no token is issued</td></tr>
<tr><td>credentials</td><td>user_id</td><td>uuid</td><td>PK, FK → users.id</td><td>no</td><td>One current password</td></tr>
<tr><td>credentials</td><td>password_hash</td><td>text</td><td></td><td>no</td><td>Hash string only</td></tr>
<tr><td>refresh_tokens</td><td>id</td><td>uuid</td><td>PK</td><td>no</td><td></td></tr>
<tr><td>refresh_tokens</td><td>user_id</td><td>uuid</td><td>FK → users.id</td><td>no</td><td></td></tr>
<tr><td>refresh_tokens</td><td>expires_at</td><td>timestamptz</td><td></td><td>no</td><td>Follows M01-refresh-ttl</td></tr>
<tr><td>refresh_tokens</td><td>revoked_at</td><td>timestamptz</td><td></td><td>yes</td><td></td></tr>
</tbody>
</table>

<table class="schema-table">
<thead>
<tr><th>Table</th><th>Index</th><th>Columns</th></tr>
</thead>
<tbody>
<tr><td>users</td><td>uq_users_login</td><td>login</td></tr>
<tr><td>refresh_tokens</td><td>ix_refresh_tokens_user</td><td>user_id</td></tr>
</tbody>
</table>

<table class="schema-table">
<thead>
<tr><th>Foreign key to another feature</th><th>Column</th><th>Target table</th><th>Target feature</th></tr>
</thead>
<tbody>
<tr><td>none</td><td>—</td><td>—</td><td>—</td></tr>
</tbody>
</table>

`user_roles.user_id` points at `users.id` and is declared in [`../permission/feature.md`](../permission/feature.md), because Authorization owns that table.

## 5. Feature decisions

Only choices that belong to this feature. Do not repeat the signing algorithm, token lifetimes, or claim set already accepted in section 3 of the overview.

| ID | Decision | Chosen | Rejected | Why |
|----|----------|--------|----------|-----|
| AUTH-hash | Password hash | Argon2id | bcrypt | Only this feature stores passwords |
| AUTH-lockout | Lock after a wrong password | 5 failures / 15 minutes | Locked until an admin unlocks | Short window, expires on its own |
| AUTH-rotate | Refresh token is single-use | Yes: issue a new token and revoke the old one | Keep one refresh token until expiry | A stolen token is rejected on the next use |

## 6. Operations

The trust boundary is the authentication process. Raw passwords and the RS256 private key do not leave that process. The private key lives in the secret manager (M01-key). Sign-in is rejected when `disabled_at` is set, when the password is wrong, or when the refresh token is revoked or expired.
