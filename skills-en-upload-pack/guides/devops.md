# ⚙️ DevOps and deployment

*Ship often, recover quickly, sleep well*

## Why this matters

Reliable delivery is a habit: small changes, automated checks, visible health and a fast way back. This guide covers the practices that make releases boring, which is exactly what you want.

## The mental model

Aim for a pipeline where every change is built, tested and deployed the same way, with monitoring that tells you in minutes if something is wrong and a rollback that takes minutes, not hours.

## A path you can follow

### Starter

- Build and test automatically on every pull request.
- Deploy from the pipeline, never from a laptop.
- Use small, pinned container images that run as a non-root user.
- Expose a health endpoint.

### Solid

- Deploy to staging first and watch errors after production deploys.
- Make migrations backward compatible so old and new code can coexist.
- Store infrastructure in version-controlled code and review changes.
- Set budgets and alerts for cloud costs.

### Advanced

- Release gradually with canary or blue-green strategies.
- Alert on user impact and link a runbook from every alert.
- Practice incident response and write blameless reviews.
- Rehearse disaster recovery twice a year.

## Common mistakes and fixes

| Mistake | Fix |
|---|---|
| Deploying on Friday evening with no watcher | Deploy early in the week and watch the first 15 minutes. |
| A health check that always returns OK | Check the real dependencies. |
| Rollback that was never rehearsed | Practice it and keep the previous version ready. |
| Alerting on every error | Alert on symptoms that affect users and review noise monthly. |
| Manual changes in a cloud console | Make changes in code so environments can be rebuilt. |

## Worked example: A safe release

1. Merge to main; the pipeline builds and tests.
2. Deploy to staging and run smoke tests.
3. Release to 5 percent of traffic and compare errors and latency.
4. Promote in steps while watching the dashboard.
5. If a metric degrades, roll back automatically or by one command.

## Copy-paste checklist

- [ ] Pipeline builds, tests and deploys
- [ ] Health endpoint checks dependencies
- [ ] Images pinned and non-root
- [ ] Staging mirrors production
- [ ] Migrations backward compatible
- [ ] Rollback rehearsed
- [ ] Alerts tied to user impact
- [ ] Runbooks linked from alerts
- [ ] Cost alerts configured
- [ ] Infrastructure stored as code

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`cost-control`](../skills/devops/cost-control/SKILL.md) | Keep cloud costs in check |
| [`deploy-checklist`](../skills/devops/deploy-checklist/SKILL.md) | Deploy without surprises |
| [`docker-basics`](../skills/devops/docker-basics/SKILL.md) | Containers that behave |
| [`health-checks`](../skills/devops/health-checks/SKILL.md) | Know if the service is alive |
| [`infrastructure-as-code`](../skills/devops/infrastructure-as-code/SKILL.md) | Describe infrastructure in files |
| [`observability`](../skills/devops/observability/SKILL.md) | See what the system is doing |
| [`rollbacks`](../skills/devops/rollbacks/SKILL.md) | Undo a bad release fast |
| [`zero-downtime-migrations`](../skills/devops/zero-downtime-migrations/SKILL.md) | Change the schema while running |
