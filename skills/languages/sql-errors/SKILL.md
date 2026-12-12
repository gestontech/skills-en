---
name: sql-errors
description: "Handle errors in SQL. Category: Language-specific practices."
---

# sql-errors

## When to use
Handle errors in SQL.

## Rules
1. Check constraints and handle failed statements in transactions.
2. Add context when you pass an error up.
3. Never swallow an error silently.
4. Show users a clear message and log the details.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
