# Review — M01 Users and access control

Latest score. The score is against the draft, not the CSS-styled final.

**Artifact type:** Module Design
**Verdict:** PASS_WITH_NOTES
**Module score:** 90

### Rubric scores — module overview

| Dimension | Score (0–max) | Max | Notes |
|-----------|---------------|-----|-------|
| D1 Traceability | 23 | 25 | All three section 4.1 groups are present. `audit` is deferred and has no folder |
| D2 Platform fit | 18 | 20 | JWT comes from P-auth. Signing parameters are in section 3 |
| D3 Data ownership | 23 | 25 | `AUDIT_EVENT` has no columns. Each table has one owner |
| D4 Scope | 14 | 15 | Neighbors match section 4 |
| D5 Template readiness | 14 | 15 | Sections 1–5 are present |
| **Overall** | **92** | **100** | |

### Rubric scores — auth

| Dimension | Score (0–max) | Max | Notes |
|-----------|---------------|-----|-------|
| D1 Traceability | 18 | 20 | Matches `features/auth/feature_draft.md` |
| D2 Stack | 18 | 20 | Argon2id appears only in this feature |
| D3 Physical data | 23 | 25 | The reverse foreign key is declared on the permission side |
| D4 Behavior | 18 | 20 | A trust boundary is present |
| D5 Template readiness | 14 | 15 | Sections 1–6 are present |
| **Overall** | **91** | **100** | |

### Rubric scores — permission

| Dimension | Score (0–max) | Max | Notes |
|-----------|---------------|-----|-------|
| D1 Traceability | 18 | 20 | Matches `features/permission/feature_draft.md` |
| D2 Stack | 17 | 20 | Claims are not chosen again |
| D3 Physical data | 22 | 25 | `user_roles.user_id` points at `users` |
| D4 Behavior | 17 | 20 | Expiry is a denial, not a new token |
| D5 Template readiness | 14 | 15 | Sections 1–6 are present |
| **Overall** | **88** | **100** | |

## Module gate

PASS_WITH_NOTES. No Critical findings. One suggestion: when Monitoring is reopened, add its table to the overview index before creating `features/audit/feature.md`.

Writer may run after the user accepts and security is not FAIL.
