# 🧱 Code quality

*Readable, testable code that is cheap to change*

Quality code is code the next person can change safely. Names, small functions, honest error handling and tests do most of the work.

## Why this matters

Most of a project’s cost is changing code, not writing it. Clear code turns changes into hours instead of weeks.

## The mental model

- **Read-ability first.** Code is read far more than written.
- **Small units.** One function, one job.
- **Fail loudly,** never silently.

## The playbook

1. Name things by what they mean: verbs for actions, nouns for data.
2. Keep functions under about 30 lines with at most three parameters.
3. Return early to avoid deep nesting.
4. Handle errors specifically; log with context; never leave an empty catch.
5. Keep secrets in environment variables, never in code.
6. Add tests for behavior, then refactor under their protection.

## Common mistakes

- Abbreviations like d, tmp, data2.
- Functions that do several things.
- Catching everything and continuing.
- Copy-pasted blocks that drift apart.
- Comments that describe what, not why.
- Secrets committed “temporarily”.

## Worked example

| Smell | Fix |
|---|---|
| A 200-line function | Extract five functions with clear names |
| Deep nesting | Guard clauses and early returns |
| Magic numbers | Named constants |
| Repeated logic | One function, called from each place |
| Mystery variable | Rename to the meaning |

## When to do what

| Situation | Do this |
|---|---|
| Unsure what to refactor | Start with the code you must change next |
| No tests exist | Write one test around the behavior, then refactor |
| Big legacy file | Wrap in tests, then split gradually |
| Style debates | Adopt a formatter and stop discussing |

## Checklist

- [ ] Names understood without comments.
- [ ] Functions short with few parameters.
- [ ] No swallowed errors.
- [ ] No secrets in the repository.
- [ ] Tests cover the behavior.
- [ ] Formatter and linter run in CI.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`caching`](../skills/code/caching/SKILL.md) | Cache with care |
| [`database-design`](../skills/code/database-design/SKILL.md) | Well-organized data |
| [`error-boundaries`](../skills/code/error-boundaries/SKILL.md) | Contain failures |
| [`error-handling`](../skills/code/error-handling/SKILL.md) | Handle errors without hiding them |
| [`feature-flags`](../skills/code/feature-flags/SKILL.md) | Ship safely behind flags |
| [`input-validation`](../skills/code/input-validation/SKILL.md) | Never trust input |
| [`logging`](../skills/code/logging/SKILL.md) | Useful logs |
| [`migrations`](../skills/code/migrations/SKILL.md) | Change the database safely |
| [`monorepo-basics`](../skills/code/monorepo-basics/SKILL.md) | Organize many packages in one repo |
| [`naming`](../skills/code/naming/SKILL.md) | Names that speak |
| [`pagination`](../skills/code/pagination/SKILL.md) | Page through big lists |
| [`rest-api`](../skills/code/rest-api/SKILL.md) | Clear APIs |
| [`secrets-env`](../skills/code/secrets-env/SKILL.md) | Protect keys |
| [`short-functions`](../skills/code/short-functions/SKILL.md) | Simple functions |
| [`unit-tests`](../skills/code/unit-tests/SKILL.md) | Reliable tests |
