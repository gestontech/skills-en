# Evals: semantic-release

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: automatic, predictable versions.”

**Pass when:**
- Commits follow the format
- Changelog generated
- Tags match versions

## Scenario 2: repair
**Prompt:** “Here is the current state: Version bumped by hand. Improve it.”

**Pass when:**
- The result moves toward: Version computed from commits
- Commits follow the format
- Changelog generated
- Tags match versions

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use conventional commit messages
- The agent says what it skipped and why
