# Evals: conversion-funnel

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: from visitor to customer.”

**Pass when:**
- List every step from visit to purchase
- Measure drop-off at each step
- Fix the biggest leak first

## Scenario 2: repair
**Prompt:** “Here is the current state: Improve the page you like best. Improve it.”

**Pass when:**
- The result moves toward: Signup step loses 60 percent, so fix that step first
- List every step from visit to purchase
- Measure drop-off at each step
- Fix the biggest leak first

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: List every step from visit to purchase
- The agent says what it skipped and why
