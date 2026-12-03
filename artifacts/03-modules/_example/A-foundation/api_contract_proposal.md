# API contract proposal

Temporary file. It exists only while the success, error, codes, and pagination sections are still being chosen. When every section is pending, the host writes `api_contract.md` for review and deletes this file.

Kept in the example folder so the path is visible. A completed project no longer has this file.

Follows the accepted `P-api` bullet. Does not choose a stack row. These recommendations are the default when the user adds no further description.

## Success

Status: pending
Recommend `{ "error": null, "data": {}, "message": "success", "detail": null }`. `message` is the literal `success`. `data` is the resource or the list. `detail` is null.
Reject `{ data, meta }` because success and error then use different objects, and `meta` is a fifth field the default does not have.

## Error

Status: pending
Recommend `{ "error": "common_001", "data": null, "message": "Request failed", "detail": null }`. `error` is the opaque code. `message` does not restate what the code means.
Reject `{ code, message, details }` because `code` plus a descriptive token is a different envelope, and `details` is not the default field.

## Codes

Status: pending
Recommend `<domain>_<nnn>`: `common_001` through `common_005`, and `auth_001` for a rejected sign-in. The meaning of each number stays in the contract for implementers and is not sent as the code.
Reject `auth.validation_failed` and `common.not_found`. Those words name the failed check and give an attacker the branch that ran.

## Pagination

Status: pending
Recommend cursor + limit inside `data` (`items`, `cursor`, `limit`). `cursor` is null on the last page. `error` stays null and `message` stays `success`.
Reject page + offset because inserts between pages skip or repeat rows. Reject a `meta` object because the default has no fifth field.
