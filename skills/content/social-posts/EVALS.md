# Evals: social-posts

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: effective social posts.”

**Pass when:**
- Open with the point
- Write for one platform at a time
- Add one clear action

## Scenario 2: repair
**Prompt:** “Here is the current state: A generic post with ten hashtags. Improve it.”

**Pass when:**
- The result moves toward: A concrete result in the first line plus one link
- Open with the point
- Write for one platform at a time
- Add one clear action

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Open with the point
- The agent says what it skipped and why
