---
name: password-storage
description: "Store passwords safely. Category: Security."
---

# password-storage

## When to use
Store passwords safely.

## Rules
1. Hash with Argon2id, scrypt or bcrypt.
2. Use a unique salt for each password.
3. Set a sensible cost factor.
4. Never store or log plain passwords.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
