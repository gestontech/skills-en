---
name: ssrf-prevention
description: "Stop server-side request forgery. Category: Cybersecurity."
---

# ssrf-prevention

## When to use
Stop server-side request forgery.

## Rules
1. Allow only known hosts when fetching URLs.
2. Block internal and metadata addresses.
3. Resolve DNS and check the final IP.
4. Avoid following redirects blindly.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
