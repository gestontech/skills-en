# Evals: launch-on-github

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: prepare and launch a GitHub repository: README, topics, demo, release, launch messages.”

**Pass when:**
- Write a README that explains the value in ten seconds
- Add topics, a license and a demo
- Publish a tagged release

## Scenario 2: repair
**Prompt:** “Here is the current state: Buy stars and post the link everywhere. Improve it.”

**Pass when:**
- The result moves toward: Clear README, demo GIF, v1.0.0 release, one honest post
- Write a README that explains the value in ten seconds
- Add topics, a license and a demo
- Publish a tagged release

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write a README that explains the value in ten seconds
- The agent says what it skipped and why
