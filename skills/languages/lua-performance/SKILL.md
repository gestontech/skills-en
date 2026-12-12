---
name: lua-performance
description: "Speed up Lua code. Category: Language-specific practices."
---

# lua-performance

## When to use
Speed up Lua code.

## Rules
1. Profile with LuaJIT profiler and os.clock before changing code.
2. Use local variables and avoid creating garbage in loops.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
