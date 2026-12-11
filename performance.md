# ⚡ Performance

*Measure first, then make it fast and keep it fast*

Fast software is not about clever tricks. It is about measuring, finding the one thing that dominates, and fixing that. Everything else is noise.

## Why this matters

Speed affects conversion, retention, cost and sleep. A page that loads a second slower loses visitors. A query that scans a table burns money. But optimizing the wrong thing wastes time and makes code harder to read.

## The mental model: measure, change one thing, measure again

1. Define a target in numbers.
2. Measure the current state on realistic data.
3. Find the biggest contributor.
4. Change one thing.
5. Measure again. Keep the change only if it helped.

## Where time usually goes

| Symptom | Likely cause | First tool |
|---|---|---|
| Page feels slow to appear | Large images, blocking scripts, slow server | Browser performance panel |
| API endpoint is slow | Too many queries, missing index, slow external call | Query log and plan |
| Gets slower under load | Lock contention, small pools, memory pressure | Load test and metrics |
| Memory keeps growing | Unbounded caches, leaked listeners | Heap snapshot over time |
| App feels janky | Heavy work on the main thread | Profiler |

## Targets worth using

| Area | Good target |
|---|---|
| Largest content paint | under 2.5 seconds |
| Interaction latency | under 200 ms |
| Layout shift | under 0.1 |
| API response (p95) | under 300 ms for typical reads |
| Initial JavaScript | under 200 KB compressed |

## The playbook

1. **Pick one user journey** and a numeric target.
2. **Record a baseline** with real tools, not guesses.
3. **Fix the biggest item first:**
   - Database: add the right index, remove N plus one queries, select only needed columns.
   - Network: compress, cache, use a CDN, reduce round trips.
   - Frontend: serve right-sized images, lazy-load below the fold, split code, reserve space.
   - CPU: move heavy work off the main thread or to a background job.
4. **Set a budget** and fail the build when it is exceeded.
5. **Monitor in production** with real-user data.

## Common mistakes

- Optimizing before measuring.
- Measuring on a fast laptop and a small dataset.
- Caching without a clear invalidation plan.
- Fixing five things at once, so nobody knows what worked.
- Averages instead of percentiles: the slow tail is what users feel.
- Adding complexity for a gain nobody can detect.

## Worked example: an endpoint from 2 seconds to 200 milliseconds

| Step | Finding | Change | Result |
|---|---|---|---|
| Baseline | 2.0 s, 63 queries | none | |
| Profile | One query per list item (N plus one) | Load related rows in one query | 0.9 s |
| Plan check | Filter column has no index | Add an index | 0.4 s |
| Payload | Returns 40 unused columns | Select needed columns | 0.3 s |
| Cache | Same result requested often | Cache for 60 seconds with explicit invalidation | 0.2 s |

Each change was measured separately, so each can be justified and, if needed, reverted.

## When to do what

| Situation | Do this |
|---|---|
| “It is slow” | Reproduce with a number and a profile |
| Slow only for some users | Segment by device, region, data size |
| Slower after a release | Compare profiles before and after |
| Performance regression keeps returning | Add a budget check to CI |

## Checklist

- [ ] A numeric target and baseline exist.
- [ ] The biggest bottleneck was identified with a tool.
- [ ] One change at a time, each measured.
- [ ] Budgets are enforced in CI.
- [ ] Real-user metrics are watched in production.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`batch-operations`](../skills/performance/batch-operations/SKILL.md) | Do work in batches |
| [`cdn-usage`](../skills/performance/cdn-usage/SKILL.md) | Serve content close to users |
| [`lazy-loading`](../skills/performance/lazy-loading/SKILL.md) | Load only what is needed |
| [`memory-leaks`](../skills/performance/memory-leaks/SKILL.md) | Find and prevent leaks |
| [`n-plus-one`](../skills/performance/n-plus-one/SKILL.md) | Avoid N plus one queries |
| [`performance-budgets`](../skills/performance/performance-budgets/SKILL.md) | Keep speed from slipping |
| [`profile-first`](../skills/performance/profile-first/SKILL.md) | Measure before optimizing |
| [`query-tuning`](../skills/performance/query-tuning/SKILL.md) | Speed up database queries |
