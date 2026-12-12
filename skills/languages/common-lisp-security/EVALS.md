# Evals: common-lisp-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common Common Lisp security traps.”

**Pass when:**
- Never read or eval untrusted data
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: (read-from-string input). Improve it.”

**Pass when:**
- The result moves toward: (let ((*read-eval* nil)) (read-from-string input))
- Never read or eval untrusted data
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never read or eval untrusted data
- The agent says what it skipped and why
