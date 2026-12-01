# Platform decisions

Shared contract for every module. This example is already accepted. Later jobs cite these rows and do not choose them again.

Naming and how to write code are not here. See [`coding_conventions.md`](coding_conventions.md).

| ID | Area | Chosen | Rejected | Status | Date |
|----|------|--------|----------|--------|------|
| P-runtime | runtime | Node.js 22 | Bun | accepted | 2026-12-01 |
| P-database | database | PostgreSQL 16 | MySQL | accepted | 2026-12-01 |
| P-api | api | REST JSON | GraphQL | accepted | 2026-12-01 |
| P-auth | auth | JWT | Server-side session cookie | accepted | 2026-12-01 |
| P-id | id | UUID v7 | Auto-increment integer | accepted | 2026-12-01 |
| P-time | time | `timestamptz`, stored in UTC | `timestamp` without a time zone | accepted | 2026-12-01 |
| P-error | error | `{ code, message, details }` | A separate envelope per module | accepted | 2026-12-01 |
| P-pagination | pagination | Cursor `cursor` + `limit` | `page` + `offset` | accepted | 2026-12-01 |

`platform.ready` is true because P-runtime, P-database, P-api, and P-auth are all `accepted`. The four rows after those are integration contracts. They do not change that flag.
