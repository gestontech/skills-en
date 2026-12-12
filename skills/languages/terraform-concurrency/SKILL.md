---
name: terraform-concurrency
description: "Write safe concurrent Terraform. Category: Language-specific practices."
---

# terraform-concurrency

## When to use
Write safe concurrent Terraform.

## Rules
1. Understand the dependency graph and limit parallelism where needed.
2. Use remote state with locking.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
