# 🗃️ Databases

*Keep data fast, safe and changeable*

## Why this matters

Databases outlive almost every other part of a system. Choices about schema, indexes and migrations are expensive to undo. This guide helps you make them with the future in mind.

## The mental model

Model for the questions you will ask. Keep one source of truth, protect it with constraints, and change it in small, reversible steps. Treat backups as unproven until you have restored one.

## A path you can follow

### Starter

- Give every table a primary key and use foreign keys.
- Index the columns you filter and join on.
- Store money as integers in minor units.
- Back up automatically and keep copies off the server.

### Solid

- Use a connection pool sized for the database, not the application.
- Read query plans before and after adding indexes.
- Use read replicas for reads that tolerate lag.
- Write each migration as a small, reversible file.

### Advanced

- Partition very large tables and drop old partitions instead of deleting rows.
- Backfill in batches and build indexes without long locks.
- Archive cold data on a schedule.
- Review every schema change with a checklist.

## Common mistakes and fixes

| Mistake | Fix |
|---|---|
| A migration that locks a huge table | Add columns safely, backfill in batches and create indexes concurrently. |
| One connection per request | Use a pool and set timeouts. |
| Reading your own write from a lagging replica | Route those reads to the primary. |
| Storing prices as floating point | Use integers in cents or a decimal type. |
| Backups that were never restored | Restore into a test environment every month. |

## Worked example: Adding a column to a very large table

1. Add the column as nullable with no default.
2. Deploy code that writes to both the old and new places.
3. Backfill existing rows in small batches with pauses.
4. Add constraints and indexes concurrently once complete.
5. Switch reads to the new column and remove the old path later.

## Copy-paste checklist

- [ ] Primary and foreign keys defined
- [ ] Indexes match main queries
- [ ] Pool sized and timeouts set
- [ ] Migrations reversible and small
- [ ] Backups automatic and restored recently
- [ ] Replica lag monitored
- [ ] Money stored safely
- [ ] Old data archived
- [ ] Schema changes reviewed
- [ ] Large changes rehearsed on a copy

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`connection-pooling`](../skills/databases/connection-pooling/SKILL.md) | Pool connections properly |
| [`data-archiving`](../skills/databases/data-archiving/SKILL.md) | Archive old data |
| [`full-text-search-tuning`](../skills/databases/full-text-search-tuning/SKILL.md) | Improve search relevance |
| [`large-scale-migrations`](../skills/databases/large-scale-migrations/SKILL.md) | Migrate big tables safely |
| [`nosql-modeling`](../skills/databases/nosql-modeling/SKILL.md) | Model for document stores |
| [`partitioning-tables`](../skills/databases/partitioning-tables/SKILL.md) | Split large tables |
| [`read-write-splitting`](../skills/databases/read-write-splitting/SKILL.md) | Split reads and writes carefully |
| [`redis-patterns`](../skills/databases/redis-patterns/SKILL.md) | Use in-memory stores well |
| [`replication-basics`](../skills/databases/replication-basics/SKILL.md) | Replicate for resilience and reads |
| [`schema-review`](../skills/databases/schema-review/SKILL.md) | Review schema changes |
