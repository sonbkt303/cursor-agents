# M01 — Authentication

Sample feature deliverable. A real Writer pastes CSS from `templates/document-style.md`. This file is `features/auth/feature.md`.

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
sequenceDiagram
  participant Client
  participant Auth
  participant Db
  Client->>Auth: identifier + password
  Auth->>Db: read users and credentials
  Auth-->>Client: access token and refresh token
```

Wrong password: return `auth.invalid_credentials`, and do not say whether the identifier exists. Five failures in fifteen minutes lock sign-in for that identifier.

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

| Table | Column | Type | Key | Nullable | Notes |
|-------|--------|------|-----|----------|-------|
| users | id | uuid | PK | no | P-id, UUID v7 |
| users | login | text | UK | no | Sign-in identifier |
| users | disabled_at | timestamptz | | yes | When set, no token is issued |
| credentials | user_id | uuid | PK, FK → users.id | no | One current password |
| credentials | password_hash | text | | no | Hash string only |
| refresh_tokens | id | uuid | PK | no | |
| refresh_tokens | user_id | uuid | FK → users.id | no | |
| refresh_tokens | expires_at | timestamptz | | no | Follows M01-refresh-ttl |
| refresh_tokens | revoked_at | timestamptz | | yes | |

| Table | Index | Columns |
|-------|-------|---------|
| users | uq_users_login | login |
| refresh_tokens | ix_refresh_tokens_user | user_id |

| Foreign key to another feature | Column | Target table | Target feature |
|-------------------------------|--------|--------------|----------------|
| none | — | — | — |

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
