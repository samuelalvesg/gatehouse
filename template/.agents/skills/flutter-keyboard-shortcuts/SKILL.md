---
name: flutter-keyboard-shortcuts
description: Adds keyboard shortcuts to a Flutter app for desktop and web without collisions (modifier choice, focus anchor, binding, switch-off and tests). Use when a Flutter screen gets shortcuts or keyboard navigation beyond Tab and Enter.
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Flutter keyboard shortcuts

## Steps
1. Choose the modifier: Alt+digit, not Ctrl+digit, because browsers reserve Ctrl+digit. Check the reserved-key list against a source (NOT VERIFIED until one is added).
2. Add a focus-scope anchor so shortcuts fire when nothing has focus.
3. Bind with `Shortcuts` and `Actions` (or `CallbackShortcuts`); keep the bindings in one place.
4. Allow switching the shortcuts off in settings.
5. Show the shortcuts in a help screen and in tooltips.
6. Test with `tester.sendKeyEvent`; check focus order and that the focus ring shows only for keyboard input.

## Checks
- No shortcut duplicates a browser or OS key.
- Shortcuts are documented and can be switched off.
- The focus ring is keyboard-only.

## Output
Steps followed, then each check as PASS, FAIL or NOT VERIFIED.
