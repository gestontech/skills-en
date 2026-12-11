# 🎨 Interface design

*Interfaces that look professional, not generated*

Good interface design is mostly restraint: few fonts, few colors, consistent spacing, honest copy. It is learnable with rules, not talent.

## Why this matters

People judge trust and quality in seconds. A consistent, readable interface lowers support costs and raises completion rates.

## The mental model

- **Consistency beats creativity.** Reuse the same few choices everywhere.
- **Hierarchy guides the eye.** Size, weight and space say what matters.
- **Every state is a screen.** Empty, loading, error and success all need design.

## The playbook

1. Pick one typeface with two weights and a type scale of six to eight sizes.
2. Choose one accent color; build everything else from neutrals.
3. Set a spacing scale (4, 8, 16, 24, 32, 48) and use nothing else.
4. Choose one icon set with one stroke weight.
5. Write real copy; verbs on buttons, errors that explain the fix.
6. Design all states, light and dark, then test contrast.

## Common mistakes

- Five bright colors at once.
- Different spacing values on every screen.
- Lorem ipsum and “Click here” left in.
- Dark mode as an afterthought with black text on dark gray.
- Mixed icon styles and emoji as icons.
- Forms with placeholders as labels.

## Worked example

| Screen | Decision |
|---|---|
| Sign-up form | One column, labels above, “Create my account” button |
| Error | Red text plus icon, says what to change |
| Empty list | Explains why it is empty and offers one action |
| Dark theme | Swap color tokens, keep components unchanged |
| Buttons | One primary per screen, verb-first labels |

## When to do what

| Situation | Do this |
|---|---|
| You need consistency fast | Define design tokens first |
| Many themes | Use semantic tokens, not raw values |
| Accessibility doubts | Check 4.5 to 1 contrast and focus states |
| Team grows | Start a small design system |

## Checklist

- [ ] One typeface, one accent, one spacing scale.
- [ ] All states designed, including empty and error.
- [ ] Contrast checked in both themes.
- [ ] Touch targets at least 44 pixels.
- [ ] Real copy with verb-first buttons.
- [ ] Screenshot reviewed on a phone.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`accessibility`](../skills/design/accessibility/SKILL.md) | Make the interface usable by everyone |
| [`anti-slop-ui`](../skills/design/anti-slop-ui/SKILL.md) | Make an interface look professional, not AI-generated |
| [`color-palette`](../skills/design/color-palette/SKILL.md) | Build a coherent palette |
| [`dark-mode`](../skills/design/dark-mode/SKILL.md) | Ship a clean dark mode |
| [`dark-patterns-avoid`](../skills/design/dark-patterns-avoid/SKILL.md) | Avoid manipulative design |
| [`design-tokens`](../skills/design/design-tokens/SKILL.md) | Centralize design decisions |
| [`empty-states`](../skills/design/empty-states/SKILL.md) | Handle empty, loading and error screens |
| [`forms`](../skills/design/forms/SKILL.md) | Design forms people finish |
| [`icons`](../skills/design/icons/SKILL.md) | Use consistent icons |
| [`microcopy`](../skills/design/microcopy/SKILL.md) | Short interface text that guides |
| [`mobile-navigation`](../skills/design/mobile-navigation/SKILL.md) | Organize app and site navigation |
| [`motion`](../skills/design/motion/SKILL.md) | Animation with purpose |
| [`responsive-layout`](../skills/design/responsive-layout/SKILL.md) | Layouts that adapt to every screen |
| [`spacing`](../skills/design/spacing/SKILL.md) | Space and align elements |
| [`typography`](../skills/design/typography/SKILL.md) | Choose and tune fonts |
