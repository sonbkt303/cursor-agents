# M01 — Authorization

Sample feature deliverable. This file is `features/permission/feature.md`.

<p class="report-meta">
  <strong>Version:</strong> 0.1 &nbsp;|&nbsp;
  <strong>Status:</strong> Draft — feature design &nbsp;|&nbsp;
  <strong>Audience:</strong> Tech leads, implementers &nbsp;|&nbsp;
  <strong>Last updated:</strong> 2026-12-01 &nbsp;|&nbsp;
  <strong>Module:</strong> M01 <code>auth-rbac</code> &nbsp;|&nbsp;
  <strong>Feature:</strong> <code>permission</code>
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

This feature assigns roles to a person and answers one question: does this person have this permission code? It does not issue tokens and does not store passwords — that belongs to [`../auth/feature.md`](../auth/feature.md).

</div>

## 1. Source

One section 4.1 group: Authorization. Module overview: [`../module_overview.md`](../module_overview.md). Technical source: section 4.1 of M01.

| Node in the group | Work |
|-------------------|------|
| Roles | Create a role and attach permission codes |
| Assignment | Attach a role to a user |
| Check | Return yes or no for one permission code |

## 2. Flow

<p class="diagram-caption">Figure 2.1 — Permission check</p>

```mermaid
sequenceDiagram
  participant Api as Calling module
  participant Perm as Authorization
  Api->>Perm: sub + permission code
  Perm-->>Api: allow or deny
```

Expired access token: deny, and do not issue a new token. Refresh belongs to Authentication.

## 3. Contract

| Operation | Caller | Input | Output |
|-----------|--------|-------|--------|
| `PUT /users/{id}/roles` | An admin who may assign roles | list of role ids | roles currently attached |
| `GET /access-checks` | Any module | sub, permission code | `allowed: true \| false` |

| Event | When emitted | Receiver |
|-------|--------------|----------|
| no events emitted | — | — |

## 4. Physical data

<p class="diagram-caption">Figure 4.1 — Authorization tables</p>

```mermaid
erDiagram
  roles {
    uuid id PK
    text code UK
  }
  permissions {
    uuid id PK
    text code UK
  }
  user_roles {
    uuid user_id PK, FK
    uuid role_id PK, FK
  }
  role_permissions {
    uuid role_id PK, FK
    uuid permission_id PK, FK
  }
  roles ||--o{ user_roles : grants
  roles ||--o{ role_permissions : has
  permissions ||--o{ role_permissions : named
```

| Table | Column | Type | Key | Nullable | Notes |
|-------|--------|------|-----|----------|-------|
| roles | id | uuid | PK | no | |
| roles | code | text | UK | no | Role code, placed in the `roles` claim |
| permissions | id | uuid | PK | no | |
| permissions | code | text | UK | no | Permission code, for example `order.create` |
| user_roles | user_id | uuid | PK, FK | no | Points at Authentication `users.id` |
| user_roles | role_id | uuid | PK, FK → roles.id | no | |
| role_permissions | role_id | uuid | PK, FK → roles.id | no | |
| role_permissions | permission_id | uuid | PK, FK → permissions.id | no | |

| Table | Index | Columns |
|-------|-------|---------|
| roles | uq_roles_code | code |
| permissions | uq_permissions_code | code |

| Foreign key to another feature | Column | Target table | Target feature |
|-------------------------------|--------|--------------|----------------|
| user_roles | user_id | users | auth |

## 5. Feature decisions

| ID | Decision | Chosen | Rejected | Why |
|----|----------|--------|----------|-----|
| PERM-cache | Cache permission-check results | 60 seconds per `sub` | Query the database on every request | Only this feature answers the check |
| PERM-default | When the user has no role | Deny | Allow | A missing assignment is not an implicit permission |

Do not choose RS256, token lifetimes, or the claim set again. Those rows are in section 3 of [`../module_overview.md`](../module_overview.md).

## 6. Operations

The trust boundary is the authorization process after it has checked the access-token signature with the public key. The signing secret does not live in this feature. A request is denied when the signature is wrong, the token is expired, or the permission code is not on a role in the claim. On `auth.session.revoked`, drop the cache for that `sub`.
