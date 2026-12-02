# Platform proposal

Temporary file. It exists only while the runtime, database, api, and auth rows are still being chosen. When all four are pending, the host writes `platform_decisions.md` for review and deletes this file.

Kept in the example folder so the path is visible. A `completed` job no longer has this file.

## Runtime

Status: pending
Uncertain: no
Recommend Node.js 22. Reject Bun because the team does not operate that runtime yet.

## Database

Status: pending
Uncertain: no
Recommend PostgreSQL 16. Reject MySQL because the design needs foreign keys and a consistent `timestamptz`.

## API

Status: pending
Uncertain: no
Recommend REST JSON. Reject GraphQL because modules talk through stable resources and do not need an open query graph.

## Auth

Status: pending
Uncertain: yes
Recommend JWT. Reject a server-side session cookie because modules call each other over APIs and do not share one browser session.

Conflicts: None
