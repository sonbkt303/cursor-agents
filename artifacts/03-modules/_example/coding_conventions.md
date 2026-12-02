# Coding conventions

Status: accepted

Guide for implementers. The module-design pipeline writes this file when you accept the convention proposal. Review does not score it.

The integration contract is [`platform_decisions.md`](platform_decisions.md). This file only describes how to write code.

## Naming

- PostgreSQL tables: `snake_case`, plural (`users`, `role_permissions`).
- Columns: `snake_case`. Primary key named `id`. Foreign key named `<singular_table>_id`.
- REST routes: plural nouns, lowercase (`/users`, `/roles`).
- Error codes: `snake_case` with a module prefix (`auth.invalid_credentials`).

## Source tree

```text
src/
  modules/
    auth-rbac/
      auth/
      permission/
  shared/
```

One designed feature (`features/auth/feature.md`) maps to one code folder `auth/`. Do not create a code folder for a deferred feature.

## Errors, logs, tests

- Return errors with the P-error envelope. Do not return a stack trace to the client.
- Logs include `request_id`. Do not log passwords, refresh tokens, or signing keys.
- A feature's tests sit next to that feature's folder. API contract tests are integration tests. Do not mock the database when checking key constraints.
