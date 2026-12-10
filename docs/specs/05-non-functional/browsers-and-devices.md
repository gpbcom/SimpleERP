🏠 [Specs](../README.md) › 📏 [Non-functional requirements](README.md) › 🖥️ Browsers and devices

# 🖥️ Browsers and devices

**Status:** ✅ specified

## Requirement

The owner chose the supported browsers and phones on 2026-12-10
([D599](../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 11):

| Where | Supported |
|---|---|
| Computer and tablet browsers | The last two major versions of Chrome, Edge, Firefox and Safari, and Firefox ESR |
| iPhone and iPad | The last two major versions of iOS |
| Android phones | Android 12 or later |

- **An older browser gets a clear message** that says which browsers work, instead of a broken screen.
- The front ends are Vue 3 web apps, and the mobile app is a progressive web app
  ([D407](../06-decisions/technical/d407-front-end.md)); no native app is needed.
- The three sizes of the [design system](../04-ux/design-system/responsive.md) (desktop, tablet and phone) work on the
  browsers above ([D34](../06-decisions/ux/d34-phone-experience.md)).

## Measures

- **Browser tests:** the Playwright tests of the front ends run against the real images, in an engine of each family
  above (Chromium for Chrome and Edge, Firefox for Firefox and its ESR, WebKit for Safari), at the desktop, tablet and
  phone sizes of the design system.
- **Phones:** the assistive technologies tested on iOS and Android are those of [Accessibility](accessibility.md).
- **The message for an older browser** is a screen of its own, tested with a browser reporting an old version; it names
  the supported browsers and links to this page.
- **Each release** moves the supported versions on: "the last two major versions" is read at the release date.

## Open questions

None.

---

⬅️ [Accessibility](accessibility.md) · ⬆️ [Up](README.md) · ➡️ [AI governance](ai-governance.md)
