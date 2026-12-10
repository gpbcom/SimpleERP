🏠 [Specs](../README.md) › 📏 [Non-functional requirements](README.md) › ♿ Accessibility

# ♿ Accessibility

**Status:** ✅ specified

## Requirement

WCAG 2.2 level AA everywhere, plus the French RGAA 4.1 checklist. See
[D46](../06-decisions/ux/d46-accessibility-standard.md) and the
[design system's accessibility page](../04-ux/design-system/accessibility.md).

## Measures

- **Standard:** WCAG 2.2 level AA and the RGAA 4.1 checklist, on every screen and every component of the
  [design system](../04-ux/design-system/README.md).
- **Automated:** axe-core runs in every Playwright test of the front ends (TEST-6); a violation fails the test, so no
  screen is merged with one.
- **Manual:** an RGAA audit of the main journeys before each release.
- **Assistive technologies:** NVDA with Firefox on Windows, VoiceOver with Safari on macOS and iOS, TalkBack on Android,
  and the keyboard alone, as the [design system's accessibility page](../04-ux/design-system/accessibility.md) lists.
- **Keyboard:** every action reachable by keyboard, with a visible focus.
- **Touch targets:** an input is 44 px high on the phone, as the design tokens set
  ([tokens](../04-ux/design-system/tokens.md)).
- **Light and dark themes** are both held to the same standard ([D43](../06-decisions/ux/d43-light-and-dark.md)).
- **Browsers and phones** the tests run on are in [Browsers and devices](browsers-and-devices.md).

## Open questions

None.

---

⬅️ [Localisation](localisation.md) · ⬆️ [Up](README.md) · ➡️ [Browsers and devices](browsers-and-devices.md)
