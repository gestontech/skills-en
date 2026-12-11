# 🧩 Design systems

*Tokens, components and governance that teams adopt*

A design system is shared decisions made reusable. Start small with tokens and a few components, and treat adoption as the real measure.

## Why this matters

Without a system, every team reinvents buttons and drifts apart. With a heavy system nobody uses, you have a museum.

## The mental model

- **Tokens first,** components second.
- **Documentation is the product.**
- **Governance enables, not blocks.**

## The playbook

1. Audit the existing interfaces and list the duplicates.
2. Define tokens for color, type, spacing, radius and motion with semantic names.
3. Build five core components first: button, input, text, card, modal.
4. Bake accessibility into every component.
5. Publish live docs with when-to-use guidance.
6. Write contribution and deprecation rules; track adoption.

## Common mistakes

- Building fifty components before anyone uses one.
- Changing token meaning silently.
- Different prop names for the same idea.
- Documentation as screenshots only.
- Removing components with no warning.
- No visual regression tests.

## Worked example

| Part | Decision |
|---|---|
| Tokens | Semantic names like color-text-primary |
| Versioning | Semantic versions and a changelog |
| Themes | Swap token values, not components |
| Deprecation | Announce, offer migration, remove after a set period |
| Adoption | Dashboard of usage and overrides |

## When to do what

| Situation | Do this |
|---|---|
| Starting out | Audit, tokens, five components |
| Many teams | Contribution model and review within a week |
| Visual bugs creep in | Add screenshot diff tests |
| Design and code drift | Export tokens from one source |

## Checklist

- [ ] Tokens are semantic and versioned.
- [ ] Core components accessible.
- [ ] Docs have live examples.
- [ ] Contribution path documented.
- [ ] Deprecation policy published.
- [ ] Adoption measured.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`accessibility-in-components`](../skills/design-systems/accessibility-in-components/SKILL.md) | Build accessibility into components |
| [`color-scales`](../skills/design-systems/color-scales/SKILL.md) | Build usable color scales |
| [`component-api-consistency`](../skills/design-systems/component-api-consistency/SKILL.md) | Make components predictable |
| [`content-guidelines`](../skills/design-systems/content-guidelines/SKILL.md) | Write interface text consistently |
| [`contribution-model`](../skills/design-systems/contribution-model/SKILL.md) | Let others contribute safely |
| [`deprecation-policy`](../skills/design-systems/deprecation-policy/SKILL.md) | Retire components without chaos |
| [`design-system-foundations`](../skills/design-systems/design-system-foundations/SKILL.md) | Start a design system well |
| [`design-to-code-sync`](../skills/design-systems/design-to-code-sync/SKILL.md) | Keep design and code aligned |
| [`documentation-sites`](../skills/design-systems/documentation-sites/SKILL.md) | Document components usefully |
| [`icon-system`](../skills/design-systems/icon-system/SKILL.md) | Run a consistent icon set |
| [`motion-guidelines`](../skills/design-systems/motion-guidelines/SKILL.md) | Standardize animation |
| [`responsive-components`](../skills/design-systems/responsive-components/SKILL.md) | Components that adapt |
| [`spacing-grid-system`](../skills/design-systems/spacing-grid-system/SKILL.md) | Define layout rules |
| [`system-adoption-metrics`](../skills/design-systems/system-adoption-metrics/SKILL.md) | Measure system usage |
| [`theming`](../skills/design-systems/theming/SKILL.md) | Support multiple themes |
| [`token-versioning`](../skills/design-systems/token-versioning/SKILL.md) | Version design tokens |
| [`typography-scale`](../skills/design-systems/typography-scale/SKILL.md) | Set a type scale |
| [`visual-regression-tests`](../skills/design-systems/visual-regression-tests/SKILL.md) | Catch unintended visual changes |
