# ♿ Accessibility

*Interfaces everyone can use*

Accessibility is building for the full range of people: keyboard users, screen reader users, low vision, motion sensitivity, and anyone on a bad day or a bright screen.

## Why this matters

It is the right thing, often a legal requirement, and it improves usability for everyone.

## The mental model

- **Native elements first.**
- **Test with real tools.**
- **Never rely on color alone.**

## The playbook

1. Target WCAG 2.2 level AA as the baseline.
2. Use real buttons, links, headings and labels.
3. Make every control reachable and visible by keyboard; manage focus in dialogs.
4. Check contrast: 4.5 to 1 for text, 3 to 1 for large text.
5. Caption speech, add transcripts and respect reduced motion.
6. Test with a screen reader on desktop and mobile.

## Common mistakes

- Accessibility overlays instead of fixing markup.
- Clickable divs.
- Placeholders as labels.
- Removing focus outlines.
- Auto-playing media.
- Claiming full compliance without tests.

## Worked example

| Element | Accessible version |
|---|---|
| Button | A real button element with a clear name |
| Form field | Visible label tied to the input; error linked |
| Dialog | Focus moves in, is trapped, returns on close |
| Error | Color plus icon plus text |
| Video | Captions and transcript |

## When to do what

| Situation | Do this |
|---|---|
| Starting out | Audit the main journey by keyboard |
| Many components | Build accessibility into the design system |
| Dynamic content | Announce changes with live regions |
| Documents | Tagged PDFs or HTML alternatives |

## Checklist

- [ ] Keyboard completes every journey.
- [ ] Focus always visible.
- [ ] Contrast checked in all themes.
- [ ] Forms labeled and errors announced.
- [ ] Media captioned.
- [ ] Screen reader tested.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`accessible-documents`](../skills/accessibility/accessible-documents/SKILL.md) | Accessible PDFs and documents |
| [`accessible-forms`](../skills/accessibility/accessible-forms/SKILL.md) | Forms everyone can complete |
| [`captions-and-transcripts`](../skills/accessibility/captions-and-transcripts/SKILL.md) | Make media accessible |
| [`color-contrast-audit`](../skills/accessibility/color-contrast-audit/SKILL.md) | Audit color contrast |
| [`focus-management`](../skills/accessibility/focus-management/SKILL.md) | Move focus on purpose |
| [`inclusive-language`](../skills/accessibility/inclusive-language/SKILL.md) | Write for everyone |
| [`keyboard-navigation`](../skills/accessibility/keyboard-navigation/SKILL.md) | Make everything usable without a mouse |
| [`motion-sensitivity`](../skills/accessibility/motion-sensitivity/SKILL.md) | Respect motion preferences |
| [`screen-reader-testing`](../skills/accessibility/screen-reader-testing/SKILL.md) | Test with assistive technology |
| [`wcag-basics`](../skills/accessibility/wcag-basics/SKILL.md) | Apply the core accessibility guidelines |
