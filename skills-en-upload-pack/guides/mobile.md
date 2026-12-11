# 📱 Mobile apps

*Useful in the first minute, light on battery and permissions*

People install apps carelessly and delete them just as quickly. The apps that last are fast to open, useful in the first minute, respectful of battery and permissions, and honest in the store.

## Why this matters

Retention is decided early. A slow start, an early sign-up wall or a pointless permission prompt costs you users you paid to acquire.

## The mental model

- **Value first:** let people do something useful before asking for anything.
- **Assume bad networks:** the app should still make sense offline.
- **Ask for little:** every permission needs a reason the user would accept.
- **Be light:** small download, quick launch, low battery use.

## The playbook

1. **Validate the idea** with a simple page or prototype before building.
2. **Define the first minute:** what is the first useful action, and how fast can they reach it?
3. **Design for offline:** cache data, queue changes, sync later, never lose input.
4. **Ask for permissions in context,** after the user understands why, and work if they say no.
5. **Keep it fast:** defer non-essential setup at launch, keep the main thread free, size images to what is displayed.
6. **Respect the battery:** batch network calls, avoid constant location updates, use the system scheduler.
7. **Secure the basics:** use the platform keystore for tokens, HTTPS only, no secrets inside the app bundle, clear data on sign-out.
8. **Prepare the store listing:** clear title, short description, a clean icon, screenshots that show benefits, a privacy policy.
9. **Release gradually:** beta testers first, then a staged rollout watching crash rates.

## Targets

| Measure | Target |
|---|---|
| Cold start | under 2 seconds |
| First useful action | under 30 seconds from install |
| Crash-free sessions | above 99.5 percent |
| Touch targets | at least 44 points |
| Download size | as small as you can justify |

## Common mistakes

- Sign-up required before showing any value.
- Requesting notifications and location at first launch.
- Blank screens when offline.
- Loading full-size images in lists.
- Storing tokens in plain preferences.
- Ignoring tablets and large text settings.
- Asking for a rating at first launch.
- Releasing to everyone at once with no crash monitoring.

## Worked example: a free expense tracker

| Area | Decision |
|---|---|
| First minute | Open straight to an “Add expense” screen; account is optional |
| Data | Stored locally first; sync when the user signs in |
| Permissions | None at start; camera asked only when scanning a receipt |
| Offline | Everything works without network; sync queue shows status |
| Speed | Defer analytics setup; load lists with thumbnails |
| Store | Title “Expense Tracker: free, no ads”; three benefit screenshots; privacy policy page |
| Release | Beta with 30 testers; 10 percent rollout; watch crash rate for two days |

## When to do what

| Situation | Do this |
|---|---|
| Needs an account | Offer guest use first; ask later |
| Heavy background work | Use the system scheduler; make tasks resumable |
| Purchases | Verify receipts on a server; handle restores |
| Many languages | Externalize strings; test long text and right-to-left |

## Checklist

- [ ] The first useful action takes under 30 seconds.
- [ ] Works offline; input is never lost.
- [ ] Permissions requested in context and optional where possible.
- [ ] Launch is fast and the app is light.
- [ ] Tokens are in the platform keystore.
- [ ] Store listing is clear and honest.
- [ ] Rollout is staged with crash monitoring.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`app-icon`](../skills/mobile/app-icon/SKILL.md) | A recognizable icon |
| [`app-store-optimization`](../skills/mobile/app-store-optimization/SKILL.md) | Be found in the stores |
| [`app-updates`](../skills/mobile/app-updates/SKILL.md) | Updates without breakage |
| [`crash-reporting`](../skills/mobile/crash-reporting/SKILL.md) | Know when the app breaks |
| [`deep-links`](../skills/mobile/deep-links/SKILL.md) | Links that open the right screen |
| [`free-model-app`](../skills/mobile/free-model-app/SKILL.md) | App with no fixed costs |
| [`media-gallery-app`](../skills/mobile/media-gallery-app/SKILL.md) | Build a fast image-heavy app |
| [`mobile-accessibility`](../skills/mobile/mobile-accessibility/SKILL.md) | Accessible mobile apps |
| [`offline-first`](../skills/mobile/offline-first/SKILL.md) | Work without a network |
| [`onboarding-flow`](../skills/mobile/onboarding-flow/SKILL.md) | First steps without friction |
| [`permissions-minimal`](../skills/mobile/permissions-minimal/SKILL.md) | Minimal permissions |
| [`play-store-listing`](../skills/mobile/play-store-listing/SKILL.md) | A Google Play listing that converts |
| [`push-notifications`](../skills/mobile/push-notifications/SKILL.md) | Respectful notifications |
| [`store-screenshots`](../skills/mobile/store-screenshots/SKILL.md) | Store screenshots that sell |
| [`app-review-guidelines`](../skills/mobile-advanced/app-review-guidelines/SKILL.md) | Pass store review |
| [`app-size-reduction`](../skills/mobile-advanced/app-size-reduction/SKILL.md) | Keep downloads small |
| [`app-startup-time`](../skills/mobile-advanced/app-startup-time/SKILL.md) | Launch fast |
| [`background-work-mobile`](../skills/mobile-advanced/background-work-mobile/SKILL.md) | Do background work correctly |
| [`battery-efficiency`](../skills/mobile-advanced/battery-efficiency/SKILL.md) | Be kind to the battery |
| [`beta-testing`](../skills/mobile-advanced/beta-testing/SKILL.md) | Run effective betas |
| [`biometric-auth`](../skills/mobile-advanced/biometric-auth/SKILL.md) | Use biometrics properly |
| [`in-app-purchases`](../skills/mobile-advanced/in-app-purchases/SKILL.md) | Handle purchases correctly |
| [`localization-mobile`](../skills/mobile-advanced/localization-mobile/SKILL.md) | Localize apps well |
| [`memory-on-mobile`](../skills/mobile-advanced/memory-on-mobile/SKILL.md) | Stay within memory limits |
| [`mobile-analytics`](../skills/mobile-advanced/mobile-analytics/SKILL.md) | Measure app usage respectfully |
| [`mobile-architecture`](../skills/mobile-advanced/mobile-architecture/SKILL.md) | Structure a mobile codebase |
| [`mobile-feature-flags`](../skills/mobile-advanced/mobile-feature-flags/SKILL.md) | Roll out features safely on mobile |
| [`network-resilience`](../skills/mobile-advanced/network-resilience/SKILL.md) | Cope with bad connections |
| [`offline-sync-conflicts`](../skills/mobile-advanced/offline-sync-conflicts/SKILL.md) | Sync data without losing edits |
| [`push-delivery`](../skills/mobile-advanced/push-delivery/SKILL.md) | Make push messages reliable |
| [`release-trains`](../skills/mobile-advanced/release-trains/SKILL.md) | Ship on a rhythm |
| [`secure-storage-mobile`](../skills/mobile-advanced/secure-storage-mobile/SKILL.md) | Store sensitive data safely |
| [`tablet-layouts`](../skills/mobile-advanced/tablet-layouts/SKILL.md) | Use large screens well |
| [`widgets-and-shortcuts`](../skills/mobile-advanced/widgets-and-shortcuts/SKILL.md) | Add quick access features |
