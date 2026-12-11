# 📊 Data and analytics

*Clean data, clear dashboards, decisions you can defend*

Analytics is asking a precise question and getting a trustworthy answer. Most problems are definitions and data quality, not charts.

## Why this matters

Dashboards nobody trusts are worse than none. Clear definitions and checks make numbers believable.

## The mental model

- **Question first,** chart second.
- **One definition per metric.**
- **Keep raw data untouched.**

## The playbook

1. Write the question and the decision it supports.
2. Define each metric once: formula, owner, source.
3. Keep a raw copy; transform into new files or tables.
4. Check row counts and totals before and after every change.
5. Build one dashboard per question with five to seven charts, labeled units and a refresh date.
6. Review weekly; remove charts no one uses.

## Common mistakes

- Thirty unlabeled charts.
- Three versions of “active user”.
- Editing the original spreadsheet.
- Floating-point money.
- Ignoring time zones.
- Reading CSV by splitting on commas.

## Worked example

| Task | Do this |
|---|---|
| Messy file | Script that reads raw data and writes a new clean file |
| Money | Store integer cents with a currency |
| Dates | UTC in storage, local in display |
| CSV | Use a real parser; declare UTF-8 |
| Metric | One catalog entry with formula and owner |

## When to do what

| Situation | Do this |
|---|---|
| Numbers disagree | Compare definitions and sources first |
| Slow queries | Read the plan and index filter columns |
| Pipeline grows | Move to scheduled, tested jobs |
| Sensitive data | Pseudonymize before analysis |

## Checklist

- [ ] The question and decision are written.
- [ ] Metrics have one definition.
- [ ] Raw data is preserved.
- [ ] Totals reconcile.
- [ ] Dashboards state units and refresh dates.
- [ ] Access to sensitive fields is limited.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`csv-handling`](../skills/data/csv-handling/SKILL.md) | Handle CSV files without bugs |
| [`dashboards`](../skills/data/dashboards/SKILL.md) | Dashboards that get used |
| [`data-cleaning`](../skills/data/data-cleaning/SKILL.md) | Clean data safely |
| [`schema-design`](../skills/data/schema-design/SKILL.md) | Design a schema that lasts |
| [`sql-querying`](../skills/data/sql-querying/SKILL.md) | Write clear SQL |
