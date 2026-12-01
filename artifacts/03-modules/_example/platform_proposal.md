# Platform proposal

Temporary file. It exists only while the runtime, database, api, and auth rows are not `accepted`. After the user accepts them, the host writes `platform_decisions.md` and deletes this file.

Kept in the example folder so the path is visible. A `completed` job no longer has this file.

## Runtime

Recommend Node.js 22. Reject Bun because the team does not operate that runtime yet.

## Database

Recommend PostgreSQL 16. Reject MySQL because the design needs foreign keys and a consistent `timestamptz`.

## API

Recommend REST JSON. Reject GraphQL because modules talk through stable resources and do not need an open query graph.

## Auth

Recommend JWT. Reject a server-side session cookie because modules call each other over APIs and do not share one browser session.

Conflicts: None
