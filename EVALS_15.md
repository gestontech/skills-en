# Evals: internal-linking

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: connect your pages.”

**Pass when:**
- No orphan pages
- Anchors descriptive
- Depth under 4

## Scenario 2: repair
**Prompt:** “Here is the current state: Link text “click here”. Improve it.”

**Pass when:**
- The result moves toward: Descriptive anchors
- No orphan pages
- Anchors descriptive
- Depth under 4

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Link related articles with descriptive text
- The agent says what it skipped and why
