# 🖥️ Frontend engineering

*Components, state and speed in the browser*

Frontend work is mostly managing state and rendering efficiently while staying accessible. Simple, local, derived state wins.

## Why this matters

Heavy bundles, tangled state and inaccessible components are the usual causes of slow, fragile interfaces.

## The mental model

- **Keep state close** to where it is used.
- **Derive, do not duplicate.**
- **Ship less JavaScript.**

## The playbook

1. Build small components with few, typed inputs.
2. Fetch data in one layer; show loading, empty and error states.
3. Derive values from state instead of storing copies.
4. Use native elements first; add ARIA only for custom widgets.
5. Split code by route and set a size budget in CI.
6. Test key journeys and keyboard use.

## Common mistakes

- One component with thirty props.
- Everything in a global store.
- Fetching inside every component.
- Divs with click handlers instead of buttons.
- Loading entire libraries for one function.
- API keys in the bundle.

## Worked example

| Need | Approach |
|---|---|
| Long list | Virtualize rows and keep keys stable |
| Form | Validate on blur and submit; keep input after errors |
| Images | Responsive sizes, lazy loading, reserved space |
| Routing | Real URLs, working back button, restored scroll |
| Failure | Friendly fallback with retry, no stack traces |

## When to do what

| Situation | Do this |
|---|---|
| State is confusing | Lift only what is shared; derive the rest |
| Bundle too large | Analyze, split by route, drop heavy libraries |
| Many variants of one element | Compose small parts |
| Accessibility bugs | Switch to native elements |

## Checklist

- [ ] Loading, empty and error states exist.
- [ ] No duplicated state.
- [ ] Initial JavaScript within budget.
- [ ] Keyboard and screen reader checked.
- [ ] No secrets in the bundle.
- [ ] Key journeys tested.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`aria-basics`](../skills/frontend/aria-basics/SKILL.md) | Use ARIA only when needed |
| [`bundle-size`](../skills/frontend/bundle-size/SKILL.md) | Keep JavaScript small |
| [`client-caching`](../skills/frontend/client-caching/SKILL.md) | Cache in the browser wisely |
| [`client-routing`](../skills/frontend/client-routing/SKILL.md) | Routing that feels solid |
| [`component-design`](../skills/frontend/component-design/SKILL.md) | Build reusable components |
| [`css-architecture`](../skills/frontend/css-architecture/SKILL.md) | Keep styles maintainable |
| [`data-fetching`](../skills/frontend/data-fetching/SKILL.md) | Fetch data without chaos |
| [`error-pages-ui`](../skills/frontend/error-pages-ui/SKILL.md) | Failure screens that help |
| [`form-validation-ui`](../skills/frontend/form-validation-ui/SKILL.md) | Validate forms kindly |
| [`frontend-security`](../skills/frontend/frontend-security/SKILL.md) | Protect the browser side |
| [`image-optimization`](../skills/frontend/image-optimization/SKILL.md) | Ship light images |
| [`list-virtualization`](../skills/frontend/list-virtualization/SKILL.md) | Render long lists fast |
| [`state-management`](../skills/frontend/state-management/SKILL.md) | Keep state simple |
