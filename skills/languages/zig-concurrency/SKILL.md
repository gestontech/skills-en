---
name: zig-concurrency
description: Use threads carefully in Zig. Category: Language-specific practices.
---

# zig-concurrency

## When to use
Use threads carefully in Zig.

## Rules
1. Use std.Thread.
2. Protect shared data with mutexes.
3. Keep ownership clear.
4. Test with thread sanitizer when available.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
