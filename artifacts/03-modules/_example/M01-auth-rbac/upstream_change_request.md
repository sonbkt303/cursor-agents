# Upstream change request

Written only when feedback is `technical_source` or `business_source`. The job then stops and does not edit drafts.

This file illustrates that case. The example job is still `completed` and is not blocked by this request.

| Field | Content |
|-------|---------|
| Class | technical_source |
| Module | M01 `auth-rbac` |
| Finding | The draft cannot add the Monitoring group to the current scope, because section 4.1 left that group out of this round |
| Change | `artifacts/02-technical-overview/technical_overview.md` section 4.1 of M01 |
| After the change | Resume this job when the source hash changes |
