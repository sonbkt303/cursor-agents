# Platform decisions

Shared contract for every module. One technology per item. Runtime and database include a major version. Naming and source layout are not in this file. See [`coding_conventions.md`](coding_conventions.md).

This sample is already locked. Later jobs cite these IDs and do not choose them again.

- **P-runtime** — Runtime: Node.js 22
- **P-database** — Database: PostgreSQL 16
- **P-api** — API: REST JSON
- **P-auth** — Auth: JWT
- **P-id** — Id: UUID v7
- **P-time** — Time: timestamptz, stored in UTC
- **P-error** — Error: { code, message, details }
- **P-pagination** — Pagination: cursor + limit

`platform.ready` is true because the first four bullets are confirmed. The four bullets after those are integration contracts. They do not change that flag.
