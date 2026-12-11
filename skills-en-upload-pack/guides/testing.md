# 🧪 Testing strategy

*Tests that give confidence without slowing you down*

Tests are how you move fast without breaking things. Good tests are cheap to run, easy to read, and fail for one clear reason. Bad tests slow you down and teach everyone to ignore red builds.

## Why this matters

Without tests, every change is a gamble and every release is a ceremony. With the right tests, you change code confidently and find bugs in seconds instead of in production.

## The mental model: a pyramid, not a cone

| Layer | What it checks | Speed | How many |
|---|---|---|---|
| Unit | One function or class, no network | Milliseconds | Many |
| Integration | Parts working together: database, queue, API | Seconds | Some |
| End-to-end | A real user journey in a real browser or device | Minutes | Few |

Rule of thumb: push every check as low in the pyramid as it can go.

## What deserves a test

- Business rules with branches and numbers (discounts, limits, permissions).
- Anything that has broken before.
- Boundaries: empty input, maximum size, first and last item.
- Error handling: what happens when a dependency fails.

## What does not

- Framework behavior you did not write.
- Trivial getters and setters.
- Private details that change every refactor.

## The playbook

1. **Name the behavior:** “A coupon cannot be used twice.”
2. **Write the smallest test** that proves it, using clear Arrange, Act, Assert steps.
3. **Watch it fail** for the right reason before you write the code.
4. **Make it pass** with the simplest change.
5. **Refactor** with the tests as a safety net.
6. **Run everything in CI** on every pull request.

## Common mistakes

- Mocking everything so nothing real is tested.
- Tests that depend on order or share state.
- Sleeping for fixed times instead of waiting for a condition.
- Chasing 100 percent coverage instead of covering risky behavior.
- One giant shared fixture nobody understands.
- Snapshot tests approved without reading the diff.
- Ignoring a flaky test instead of fixing or removing it.
- Testing implementation (which function was called) instead of results.

## Worked example: a discount function

Rule: orders over 100 get 10 percent off, capped at 50; coupons cannot stack.

| Case | Input | Expected |
|---|---|---|
| Below threshold | 99.99 | no discount |
| Exactly at threshold | 100 | 10 |
| Large order hits cap | 1,000 | 50 |
| Zero or negative | 0 | no discount, no error |
| Coupon plus automatic discount | 150 with coupon | only the better one applies |
| Invalid currency | “abc” | clear validation error |

Seven or eight table-driven tests cover the whole rule and read like documentation.

## Fixing flaky tests

1. Find the cause: time, order, shared state, network, randomness.
2. Control it: fixed clocks, isolated data, seeded random values.
3. If it cannot be fixed this week, quarantine it and track it.

## When to do what

| Situation | Do this |
|---|---|
| Logic with many branches | Unit tests with a table of cases |
| Database queries | Integration tests against a real, disposable database |
| A critical purchase journey | One end-to-end test, kept stable |
| An API other teams consume | Contract tests against a written spec |
| A bug report | Reproduce with a failing test first |

## Checklist

- [ ] Each test checks one behavior and has a clear name.
- [ ] Tests run fast and in any order.
- [ ] No real network calls in unit tests.
- [ ] Edge cases and error paths are covered.
- [ ] CI runs the full suite on every change.
- [ ] Flaky tests are fixed or quarantined within a week.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`contract-tests`](../skills/testing/contract-tests/SKILL.md) | Protect service boundaries |
| [`end-to-end-tests`](../skills/testing/end-to-end-tests/SKILL.md) | Test full user journeys |
| [`flaky-tests`](../skills/testing/flaky-tests/SKILL.md) | Fix unreliable tests |
| [`integration-tests`](../skills/testing/integration-tests/SKILL.md) | Test how parts work together |
| [`load-testing`](../skills/testing/load-testing/SKILL.md) | Know your limits before users do |
| [`mutation-testing`](../skills/testing/mutation-testing/SKILL.md) | Check that tests can fail |
| [`property-tests`](../skills/testing/property-tests/SKILL.md) | Test with generated inputs |
| [`snapshot-tests`](../skills/testing/snapshot-tests/SKILL.md) | Use snapshots carefully |
| [`test-data`](../skills/testing/test-data/SKILL.md) | Manage test data |
| [`test-pyramid`](../skills/testing/test-pyramid/SKILL.md) | Balance your test types |
