# Evals: password-storage

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: store passwords safely.”

**Pass when:**
- Hash with Argon2id, scrypt or bcrypt
- Use a unique salt for each password
- Set a sensible cost factor

## Scenario 2: repair
**Prompt:** “Here is the current state: MD5 of the password. Improve it.”

**Pass when:**
- The result moves toward: Argon2id hash with a per-user salt
- Hash with Argon2id, scrypt or bcrypt
- Use a unique salt for each password
- Set a sensible cost factor

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Hash with Argon2id, scrypt or bcrypt
- The agent says what it skipped and why
