# Platform decisions

Shared stack for every module. One technology per item. Infra, then backend, then frontend. Naming, source layout, and the JSON contract are not in this file. See [`api_contract.md`](api_contract.md) and [`coding_conventions.md`](coding_conventions.md).

This sample is already locked. Later jobs cite these IDs and do not choose them again.

- **P-infra** — Infra: Docker Compose
- **P-database** — Database: PostgreSQL 16
- **P-runtime** — Runtime: Node.js 22
- **P-backend** — Backend: NestJS 11
- **P-api** — API: REST JSON
- **P-auth** — Auth: JWT
- **P-frontend** — Frontend: React 19
- **P-frontend-build** — Frontend build: Vite 6
- **P-frontend-style** — Frontend style: Tailwind CSS 4
- **P-id** — Id: UUID v7
- **P-time** — Time: timestamptz, stored in UTC

`platform.ready` is true because every required bullet is confirmed. `platform.frontend` is `yes`. The two bullets after the required rows are integration contracts. They do not change that flag. Success, error, codes, and pagination live in `api_contract.md`.
