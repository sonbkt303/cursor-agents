# API contract

Status: accepted

Shared JSON contract between backend and frontend. Follows the locked P-api bullet. Review does not score this file.

This sample is already locked. Feature files cite it and do not invent a second envelope.

With no further description, every response uses the same four fields.

## Success

```json
{ "error": null, "data": {}, "message": "success", "detail": null }
```

`error` is null. `message` is the literal `success`. `data` is the resource or the list. `detail` is null.

## Error

```json
{ "error": "common_001", "data": null, "message": "Request failed", "detail": null }
```

`error` is an opaque code from the catalog below. `data` is null. `message` is a short client-safe sentence and does not restate the meaning column. `detail` is null, or a short note that does not name the failed check, the missing record, or whether an account exists. Do not return a stack trace.

## Codes

`<domain>_<nnn>` with a three-digit number. The token does not describe the failure. `auth.validation_failed` and `common.not_found` are rejected because the words tell an attacker which branch ran.

The meaning column is for implementers. Do not copy it into `error`, `message`, or `detail`.

| Code | Meaning (implementers only) |
|------|-----------------------------|
| `common_001` | Validation failed |
| `common_002` | Not found |
| `common_003` | Conflict |
| `common_004` | Unauthorized |
| `common_005` | Forbidden |
| `auth_001` | Sign-in rejected. Same code when the identifier is missing and when the password is wrong |

A new code is added here when the feature that introduces it is accepted. The next number in that domain is the next free integer.

## Pagination

A list puts `items`, `cursor`, and `limit` inside `data`. `cursor` is null on the last page. `limit` is the page size the client asked for. `error` stays null and `message` stays `success`. `detail` stays null.
