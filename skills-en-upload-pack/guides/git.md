# 🌿 Git workflows

*Branches, commits and merges without drama*

## Why this matters

Git is easy to use and easy to misuse. This guide covers habits that keep history readable, reviews quick and recovery possible when something goes wrong.

## The mental model

History is documentation. Each commit should explain one change and why it was made. Branches should be short-lived, reviewed and merged often. Anything shared is immutable: never rewrite it.

## A path you can follow

### Starter

- Commit small, logical changes with a message that explains why.
- Create a branch for each change and open a pull request.
- Never commit secrets or generated files.
- Pull before you start work to keep conflicts small.

### Solid

- Rebase your own unpublished branches to keep history linear.
- Protect the main branch: require reviews and passing checks.
- Tag every release with a semantic version.
- Use git bisect to find the commit that introduced a bug.

### Advanced

- Use CODEOWNERS to route reviews.
- Run fast hooks before commit and repeat them in CI.
- Adopt conventional commits and generate release notes automatically.
- Keep pull requests under a few hundred lines.

## Common mistakes and fixes

| Mistake | Fix |
|---|---|
| Force-pushing a shared branch | Never rewrite shared history. Use revert, or force with lease only on your own branch. |
| A 3,000-line pull request | Split it. Small changes are reviewed better and merged faster. |
| Committing build output | Add it to .gitignore and remove it from the repository. |
| Resolving a conflict by picking one side | Read both changes, combine the intent, and run the tests. |
| Long-lived feature branches | Merge small increments behind a feature flag. |

## Worked example: Recovering from a bad merge

1. Run git reflog to find where the branch was before the merge.
2. If the merge is not shared yet, run git reset --hard on that commit.
3. If it is already on a shared branch, run git revert -m 1 on the merge commit instead.
4. Push the fix and tell the team.
5. Add a check or test so the same mistake is caught earlier.

## Copy-paste checklist

- [ ] Commits are small with clear messages
- [ ] Main branch is protected
- [ ] Pull requests are small
- [ ] CI must pass before merging
- [ ] Secrets never committed
- [ ] Releases are tagged
- [ ] Shared history is never rewritten
- [ ] Hooks stay fast
- [ ] Branches are deleted after merging
- [ ] Reviewers are routed by ownership

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`branching-strategy`](../skills/git/branching-strategy/SKILL.md) | Choose a branching model |
| [`code-owners`](../skills/git/code-owners/SKILL.md) | Route reviews to the right people |
| [`commit-hygiene`](../skills/git/commit-hygiene/SKILL.md) | Commits others can read |
| [`git-bisect`](../skills/git/git-bisect/SKILL.md) | Find the commit that broke it |
| [`git-hooks`](../skills/git/git-hooks/SKILL.md) | Automate checks before commit |
| [`merge-conflicts`](../skills/git/merge-conflicts/SKILL.md) | Resolve conflicts calmly |
| [`rebase-safely`](../skills/git/rebase-safely/SKILL.md) | Rebase without regret |
| [`release-tagging`](../skills/git/release-tagging/SKILL.md) | Tag releases clearly |
