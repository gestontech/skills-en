# Evals: ruby-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a ruby project.”

**Pass when:**
- Setup under 10 minutes
- Ruby pinned
- Setup scripted

## Scenario 2: repair
**Prompt:** “Here is the current state: Install gems globally. Improve it.”

**Pass when:**
- The result moves toward: Bundler
- Setup under 10 minutes
- Ruby pinned
- Setup scripted

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Bundler and commit Gemfile.lock
- The agent says what it skipped and why
