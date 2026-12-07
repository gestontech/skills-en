---
name: objc-error-handling
description: Handle Objective-C errors. Category: Language-specific practices.
---

# objc-error-handling

## When to use
Handle Objective-C errors.

## Rules
1. Return NSError through an out parameter.
2. Check the return value before the error.
3. Reserve exceptions for programmer mistakes.
4. Log with context.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
