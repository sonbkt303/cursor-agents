# Security — M01 Users and access control

**Mode:** Advise
**Domain:** App
**Verdict:** PASS_WITH_NOTES

Only in-progress features that touch identity or access are in scope: `auth`, `permission`.

| Level | Finding | Control in the design |
|-------|---------|------------------------|
| Medium | A stolen refresh token stays usable until the next rotation | AUTH-rotate: single use; the next use is rejected |
| Low | A 60-second permission cache stays valid after a role is removed | PERM-cache states the window. Revoking a session clears the cache for that `sub` |

No Critical or High finding lacks a control. This report does not edit the drafts.
