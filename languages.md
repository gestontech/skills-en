# 💬 Programming languages

*How to use the language-specific skills*

Each language has its own tools and traps. The language skills give eight to ten focused checks per language so you can apply the right ones fast.

## Why this matters

The same principle looks different in each ecosystem: formatters, linters, test runners and security pitfalls vary.

## The mental model

- **Use the standard tools** of the language.
- **Automate style and checks in CI.**
- **Know the classic pitfalls** of your language.

## The playbook

1. Find your language in the category index.
2. Apply project setup first: pinned versions, lock files, standard layout.
3. Add the standard test runner and run it in CI.
4. Turn on the linter, formatter and type checker.
5. Read the security skill for the language’s classic traps.
6. Use performance and concurrency skills only after measuring.

## Common mistakes

- Mixing several formatters.
- Unpinned toolchain versions.
- Catching all errors and ignoring them.
- Optimizing before profiling.
- Copying idioms from another language.
- Skipping the language security checks.

## Worked example

| Language | Highlights |
|---|---|
| Python | Virtual environments, pytest, no pickle of untrusted data |
| JavaScript | Lock file, strict equality, avoid innerHTML |
| Go | Table tests, wrapped errors, contexts for goroutines |
| Rust | Result over panic, clippy, cargo audit |
| SQL | Parameterized queries, least-privilege roles |

## When to do what

| Situation | Do this |
|---|---|
| New project | Setup and tooling skills first |
| Slow code | Profile, then the performance skill |
| Concurrency bugs | Use the language’s concurrency skill and race detectors |
| Dependency risks | Lock files plus audit tooling |

## Checklist

- [ ] Toolchain version pinned.
- [ ] Lock file committed.
- [ ] Tests, lint and format in CI.
- [ ] Type checks on where supported.
- [ ] Language security checks reviewed.
- [ ] Performance work backed by profiles.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [All language skills](../skills/languages/README.md) | Setup, tests, errors, dependencies, lint, concurrency, performance and security for every language |
