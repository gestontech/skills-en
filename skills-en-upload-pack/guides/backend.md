# 🗄️ Backend engineering

*Jobs, queues, APIs and reliability*

Backends should answer quickly, fail safely and be easy to operate. The tools are queues, retries, timeouts and idempotency.

## Why this matters

Most outages come from slow dependencies, retries gone wrong and work done inside requests.

## The mental model

- **Requests are short.** Slow work goes to a queue.
- **Retries must be safe.**
- **Configuration is validated at startup.**

## The playbook

1. Keep requests under a second; queue anything longer.
2. Give every outbound call a timeout.
3. Retry only transient errors, with exponential backoff and jitter.
4. Make creating and charging operations idempotent with keys.
5. Run scheduled tasks with locks and alerts on missed runs.
6. Validate configuration at startup and fail fast.

## Common mistakes

- Sending email inside the request.
- Retrying instantly forever.
- Two copies of a scheduled job running together.
- Files stored as database blobs.
- Silent failures in background jobs.
- Config errors discovered mid-request.

## Worked example

| Situation | Pattern |
|---|---|
| Slow task | Queue plus status endpoint |
| Flaky dependency | Timeout, backoff, circuit breaker |
| Duplicate request | Idempotency key returns the first result |
| Large files | Object storage with signed links |
| Nightly job | Lock, log duration, alert if missed |

## When to do what

| Situation | Do this |
|---|---|
| Traffic spikes | Add queues and measure depth |
| Search needed | Start with database full-text search |
| Emails fail | Use a transactional provider with verified domain |
| Config drift | Document and validate every setting |

## Checklist

- [ ] Requests return quickly.
- [ ] Timeouts everywhere.
- [ ] Retries bounded with backoff.
- [ ] Handlers idempotent.
- [ ] Dead-letter queue and alerts.
- [ ] Config validated at startup.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`api-versioning`](../skills/backend/api-versioning/SKILL.md) | Evolve an API safely |
| [`background-jobs`](../skills/backend/background-jobs/SKILL.md) | Run slow work off the request |
| [`config-management`](../skills/backend/config-management/SKILL.md) | Manage configuration |
| [`email-sending`](../skills/backend/email-sending/SKILL.md) | Send emails that arrive |
| [`file-storage`](../skills/backend/file-storage/SKILL.md) | Store files properly |
| [`idempotent-endpoints`](../skills/backend/idempotent-endpoints/SKILL.md) | Make retries safe |
| [`message-queues`](../skills/backend/message-queues/SKILL.md) | Use queues well |
| [`retries-backoff`](../skills/backend/retries-backoff/SKILL.md) | Retry without causing storms |
| [`scheduled-tasks`](../skills/backend/scheduled-tasks/SKILL.md) | Run jobs on a schedule |
| [`search-basics`](../skills/backend/search-basics/SKILL.md) | Add useful search |
