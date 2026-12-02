# Coding convention proposal

Temporary file. It exists only while convention sections are still being chosen. When every section is pending, the host writes `coding_conventions.md` for review and deletes this file.

Kept in the example folder so the path is visible. A completed project no longer has this file.

Follows the accepted platform rows. Does not choose runtime, database, API style, or auth.

## Naming

Status: pending
Recommend PostgreSQL tables in plural `snake_case`, REST routes as plural lowercase nouns, and error codes with a module prefix.
Reject camelCase table names because the accepted database is PostgreSQL.

## Source tree

Status: pending
Recommend one code folder per in-scope feature under `src/modules/<module-slug>/`.
Reject a code folder for a deferred feature because that feature has no design file.

## Errors, logs, tests

Status: pending
Recommend the P-error envelope, a `request_id` on every log line, and no secrets in logs.
Reject a per-module error envelope because P-error is already accepted.
