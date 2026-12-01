# M01 — Users and access control

Sample deliverable. A real Writer pastes CSS from `templates/document-style.md`, then section C CSS from `templates/module-overview-template.md`.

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

Platform, quoted from [`platform_decisions.md`](../platform_decisions.md): Node.js 22, PostgreSQL 16, REST JSON, JWT.

</div>

## 1. Scope

| Feature | id | Status | Touches identity or access | File |
|---------|----|--------|----------------------------|------|
| Authentication | `auth` | in progress | yes | [`features/auth/feature.md`](features/auth/feature.md) |
| Authorization | `permission` | in progress | yes | [`features/permission/feature.md`](features/permission/feature.md) |
| Monitoring | `audit` | deferred | yes | — |

- Business: `artifacts/01-business-discovery/business_overview.md` section 3.1
- Technical: `artifacts/02-technical-overview/technical_overview.md` section 4.1 of M01
- Platform: [`platform_decisions.md`](../platform_decisions.md)

## 2. Boundary

This module owns sign-in, token issue, password change, role assignment, and permission checks.

This module calls HR to learn whether an employee is still active. The call is not reversed: HR does not read the password tables.

<p class="diagram-caption">Figure 2.1 — M01 boundary</p>

```mermaid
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

| Entity | Owning feature | Status | Notes |
|--------|----------------|--------|-------|
| USER | auth | in progress | Sign-in identity |
| CREDENTIAL | auth | in progress | Hashed password |
| REFRESH_TOKEN | auth | in progress | Refresh session |
| ROLE | permission | in progress | Role |
| PERMISSION | permission | in progress | Permission |
| USER_ROLE | permission | in progress | Role assignment |
| ROLE_PERMISSION | permission | in progress | Permission assignment |
| AUDIT_EVENT (deferred) | audit | deferred | No columns yet, no table yet |

| Table | Owning feature | Status |
|-------|----------------|--------|
| users | auth | in progress |
| credentials | auth | in progress |
| refresh_tokens | auth | in progress |
| roles | permission | in progress |
| permissions | permission | in progress |
| user_roles | permission | in progress |
| role_permissions | permission | in progress |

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
