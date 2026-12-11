# 🧬 Data engineering

*Pipelines and models you can trust in production*

Data pipelines should be repeatable, observable and honest about quality. Treat data like code: version it, test it and review it.

## Why this matters

Silent data errors spread into dashboards and models. Checks and lineage catch them early.

## The mental model

- **Idempotent steps.**
- **Raw data is immutable.**
- **Quality checks fail loudly.**

## The playbook

1. Separate extract, transform and load; log row counts at each stage.
2. Load raw data first; transform near the data.
3. Add checks for nulls, ranges, uniqueness and freshness.
4. Load incrementally with a reliable change marker; handle late and deleted rows.
5. Document lineage and owners for each dataset.
6. Monitor drift and quality for any model in production.

## Common mistakes

- Reloading everything nightly.
- Renaming columns overnight.
- Deleting rows that merely look similar.
- Local times with no zone.
- Running a notebook by hand every Monday.
- Different feature code in training and serving.

## Worked example

| Concern | Practice |
|---|---|
| Bad data | Fail the load with a clear message |
| Schema change | Add new, deprecate old, announce |
| History | Backfill month by month with throttling |
| Duplicates | Keep newest per unique key and log removals |
| Models | Track input drift and prediction quality |

## When to do what

| Situation | Do this |
|---|---|
| Pipeline grows | Add orchestration with explicit dependencies |
| Metrics disagree | Publish one metric catalog |
| Privacy concerns | Pseudonymize before loading |
| Notebook becomes a job | Move logic into tested modules |

## Checklist

- [ ] Steps rerun safely.
- [ ] Raw data preserved.
- [ ] Quality checks block bad loads.
- [ ] Lineage and owners documented.
- [ ] Backfills are throttled and verified.
- [ ] Monitoring covers freshness and drift.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`ab-test-analysis`](../skills/data-engineering/ab-test-analysis/SKILL.md) | Analyze experiments correctly |
| [`backfills`](../skills/data-engineering/backfills/SKILL.md) | Reprocess history safely |
| [`cohort-analysis`](../skills/data-engineering/cohort-analysis/SKILL.md) | Understand behavior over time |
| [`data-lineage`](../skills/data-engineering/data-lineage/SKILL.md) | Know where data comes from |
| [`data-pipelines`](../skills/data-engineering/data-pipelines/SKILL.md) | Build reliable pipelines |
| [`data-privacy-pipeline`](../skills/data-engineering/data-privacy-pipeline/SKILL.md) | Protect personal data in pipelines |
| [`data-quality-checks`](../skills/data-engineering/data-quality-checks/SKILL.md) | Catch bad data early |
| [`deduplication`](../skills/data-engineering/deduplication/SKILL.md) | Remove duplicates safely |
| [`etl-vs-elt`](../skills/data-engineering/etl-vs-elt/SKILL.md) | Choose where to transform |
| [`event-tracking-plan`](../skills/data-engineering/event-tracking-plan/SKILL.md) | Track events deliberately |
| [`feature-engineering-basics`](../skills/data-engineering/feature-engineering-basics/SKILL.md) | Prepare inputs for models |
| [`funnel-analysis`](../skills/data-engineering/funnel-analysis/SKILL.md) | Find where people drop off |
| [`incremental-loads`](../skills/data-engineering/incremental-loads/SKILL.md) | Load only what changed |
| [`metrics-definitions`](../skills/data-engineering/metrics-definitions/SKILL.md) | Define metrics once |
| [`model-monitoring`](../skills/data-engineering/model-monitoring/SKILL.md) | Watch models after launch |
| [`notebooks-to-production`](../skills/data-engineering/notebooks-to-production/SKILL.md) | Turn experiments into products |
| [`schema-evolution`](../skills/data-engineering/schema-evolution/SKILL.md) | Change schemas without breaking readers |
| [`time-series-basics`](../skills/data-engineering/time-series-basics/SKILL.md) | Handle time-based data |
| [`warehouse-modeling`](../skills/data-engineering/warehouse-modeling/SKILL.md) | Model data for analysis |
| [`workflow-orchestration`](../skills/data-engineering/workflow-orchestration/SKILL.md) | Schedule and monitor workflows |
