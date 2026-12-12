---
name: rust-errors
description: "Handle errors in Rust. Category: Language-specific practices."
---

# rust-errors

## When to use
Handle errors in Rust.

## Rules
1. Return Result, use the question mark operator and avoid unwrap in libraries.
2. Add context when you pass an error up.
3. Never swallow an error silently.
4. Show users a clear message and log the details.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
