---
name: terraform-performance
description: "Speed up Terraform code. Category: Language-specific practices."
---

# terraform-performance

## When to use
Speed up Terraform code.

## Rules
1. Profile with terraform plan and timing logs before changing code.
2. Split large states and use targeted modules.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
