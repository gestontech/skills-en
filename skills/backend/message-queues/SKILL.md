---
name: message-queues
description: "Use queues well. Category: Backend engineering."
---

# message-queues

## When to use
Use queues well.

## Rules
1. Keep messages small and self-contained.
2. Acknowledge only after success.
3. Send failures to a dead-letter queue.
4. Design consumers to be idempotent.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
