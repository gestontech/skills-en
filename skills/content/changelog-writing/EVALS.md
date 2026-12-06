# Evals: changelog-writing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: changelogs that inform.”

**Pass when:**
- Entries are user-facing
- Versions dated
- Breaking changes flagged

## Scenario 2: repair
**Prompt:** “Here is the current state: “Misc fixes”. Improve it.”

**Pass when:**
- The result moves toward: “Fixed: wallpapers no longer blur on tablets”
- Entries are user-facing
- Versions dated
- Breaking changes flagged

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Group by Added, Changed, Fixed
- The agent says what it skipped and why
