# Platform proposal

Temporary file. It exists only while required stack rows are still being chosen. When every non-deferred row is pending, the host writes `platform_decisions.md` for review and deletes this file.

Kept in the example folder so the path is visible. A `completed` job no longer has this file.

## Infra

### Host

Status: pending
Uncertain: no
Recommend Docker Compose. Reject Kubernetes because this project runs as one compose stack.

### Database

Status: pending
Uncertain: no
Recommend PostgreSQL 16. Reject MySQL because the design needs foreign keys and a consistent `timestamptz`.

## Backend

### Runtime

Status: pending
Uncertain: no
Recommend Node.js 22. Reject Bun because the team does not operate that runtime yet.

### Framework

Status: pending
Uncertain: no
Recommend NestJS 11. Reject Express 5 because modules need one module boundary and one guard style.

### API

Status: pending
Uncertain: no
Recommend REST JSON. Reject GraphQL because modules talk through stable resources and do not need an open query graph.

### Auth

Status: pending
Uncertain: yes
Recommend JWT. Reject a server-side session cookie because modules call each other over APIs and do not share one browser session.

## Frontend

### UI

Status: pending
Uncertain: no
Recommend React 19. Reject Vue 3 because the UI work is already planned as React components.

### Build

Status: pending
Uncertain: no
Recommend Vite 6. Reject webpack because the frontend does not need a custom bundle pipeline.

### Style

Status: pending
Uncertain: no
Recommend Tailwind CSS 4. Reject CSS Modules because shared layout tokens stay in one utility layer.

Conflicts: None
