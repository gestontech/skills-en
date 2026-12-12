---
name: terraform-security
description: "Avoid common Terraform security traps. Category: Language-specific practices."
---

# terraform-security

## When to use
Avoid common Terraform security traps.

## Rules
1. Never hard-code secrets or open security groups to the world.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run tfsec or trivy config and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
