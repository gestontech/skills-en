# 🔌 API design

*Interfaces developers can learn in an afternoon*

An API is a promise to people you may never meet. Good APIs are boring, consistent and hard to misuse. Changing them later is expensive, so a little design up front pays for years.

## Why this matters

Every awkward name, surprising error and silent behavior becomes a support ticket and a workaround in someone else’s code. Consistency is the cheapest quality feature you can ship.

## The mental model

Design for the person calling it, not for your database. Ask three questions of every endpoint: what is the thing, what can I do to it, and what happens when it goes wrong?

## The playbook

1. **List the resources** (nouns): users, orders, invoices. Keep names plural and consistent.
2. **Define the operations** with standard methods: read, create, replace or update, delete.
3. **Write the contract first** in an OpenAPI file. Generate docs and mock servers from it.
4. **Standardize errors, pagination and filtering** once, then reuse everywhere.
5. **Make retries safe** with idempotency keys on anything that creates or charges.
6. **Plan for change:** add fields, do not rename them; version only for breaking changes; announce deprecations early.
7. **Document with examples** that run.

## Conventions worth adopting

| Topic | Convention |
|---|---|
| Resource paths | `/users/42/orders` (plural nouns, shallow nesting) |
| Methods | GET reads, POST creates, PUT or PATCH updates, DELETE removes |
| Status codes | 200 ok, 201 created, 204 no content, 400 bad input, 401 not signed in, 403 not allowed, 404 missing, 409 conflict, 429 too many requests |
| Errors | One shape: stable code, human message, optional field details |
| Lists | Cursor pagination, a maximum page size, a stable sort order |
| Time | ISO 8601 in UTC |
| Money | Integer minor units plus a currency code |

## A consistent error shape

```json
{
  "error": {
    "code": "validation_failed",
    "message": "The email address is not valid.",
    "details": [{ "field": "email", "issue": "invalid_format" }]
  }
}
```

## Common mistakes

- Verbs in paths (`/getUserList`).
- Returning HTTP 200 with an error inside.
- Different error formats per endpoint.
- Returning every row of a growing table.
- Renaming or removing fields without a version.
- Leaking internal identifiers or stack traces.
- No rate limits or no way to tell callers about them.
- Documentation that lists endpoints but shows no examples.

## Worked example: an orders API

| Operation | Request | Notes |
|---|---|---|
| List | `GET /v1/orders?limit=50&cursor=abc` | Cursor pagination, newest first |
| Read | `GET /v1/orders/{id}` | 404 if not found or not yours |
| Create | `POST /v1/orders` with `Idempotency-Key` header | Same key returns the same order |
| Cancel | `POST /v1/orders/{id}/cancel` | Action as a sub-resource; 409 if already shipped |
| Webhook | `order.paid` event, signed | Retried with backoff; consumers must be idempotent |

Rate limits return `429` with `Retry-After` and headers for limit, remaining and reset.

## When to do what

| Situation | Do this |
|---|---|
| Need to add a field | Add it as optional; do not change existing meaning |
| Must break behavior | New version; run both; set a retirement date |
| Clients need flexible queries | Consider GraphQL, with depth and cost limits |
| Internal service-to-service calls | Consider gRPC with schemas and deadlines |
| Notifying other systems | Signed webhooks with retries and a replay tool |

## Checklist

- [ ] Resource names are plural nouns and consistent.
- [ ] One error format; correct status codes.
- [ ] Lists are paginated with a cap.
- [ ] Create and payment operations are idempotent.
- [ ] A contract file is the source of truth.
- [ ] Rate limits are documented and returned in headers.
- [ ] Docs include examples that run.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`api-auth-choices`](../skills/api-design/api-auth-choices/SKILL.md) | Pick an authentication method |
| [`api-documentation`](../skills/api-design/api-documentation/SKILL.md) | Documentation developers love |
| [`error-formats`](../skills/api-design/error-formats/SKILL.md) | Return useful errors |
| [`graphql-basics`](../skills/api-design/graphql-basics/SKILL.md) | Use GraphQL well |
| [`grpc-basics`](../skills/api-design/grpc-basics/SKILL.md) | Use gRPC well |
| [`openapi-contracts`](../skills/api-design/openapi-contracts/SKILL.md) | Contract-first APIs |
| [`rate-limit-headers`](../skills/api-design/rate-limit-headers/SKILL.md) | Communicate limits |
| [`resource-modeling`](../skills/api-design/resource-modeling/SKILL.md) | Model resources clearly |
| [`sdk-design`](../skills/api-design/sdk-design/SKILL.md) | Client libraries that feel native |
| [`webhook-design`](../skills/api-design/webhook-design/SKILL.md) | Design webhooks consumers can trust |
