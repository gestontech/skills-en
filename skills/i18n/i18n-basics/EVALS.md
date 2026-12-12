# Evals: i18n-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: prepare for many languages.”

**Pass when:**
- Move every user-facing string into resource files
- Use message keys with placeholders
- Never join translated fragments

## Scenario 2: repair
**Prompt:** “Here is the current state: "Hello " + name + "!" in the code. Improve it.”

**Pass when:**
- The result moves toward: t("greeting", { name })
- Move every user-facing string into resource files
- Use message keys with placeholders
- Never join translated fragments

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Move every user-facing string into resource files
- The agent says what it skipped and why
