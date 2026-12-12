---
name: terraform-dependencies
description: "Manage Terraform dependencies. Category: Language-specific practices."
---

# terraform-dependencies

## When to use
Manage Terraform dependencies.

## Rules
1. Manage dependencies with required_providers with version constraints and .terraform.lock.hcl.
2. Commit the lock file or pinned versions.
3. Audit with tfsec or trivy config in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
