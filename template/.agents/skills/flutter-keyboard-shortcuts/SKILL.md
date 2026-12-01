---
name: flutter-keyboard-shortcuts
description: Adds keyboard shortcuts to a Flutter app for desktop and web without collisions (modifier choice, focus anchor, binding, switch-off and tests). Use when a Flutter screen gets shortcuts or keyboard navigation beyond Tab and Enter.
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Flutter keyboard shortcuts

## Steps
1. On web and desktop, prefer Alt+digit over Ctrl+digit, because Ctrl+digit is commonly used by browsers for tab switching (NOT VERIFIED per platform; L191). Check the reserved keys for each target platform before binding.
2. Add a focus-scope anchor so shortcuts fire when nothing has focus. (project rule; NOT VERIFIED until run)
3. Bind with `Shortcuts` and `Actions` (or `CallbackShortcuts`); keep the bindings in one place. (project rule; NOT VERIFIED until run)
4. Allow switching the shortcuts off in settings. (project rule; NOT VERIFIED until run)
5. Show the shortcuts in a help screen and in tooltips. (project rule; NOT VERIFIED until run)
6. Test with `tester.sendKeyEvent`; check focus order and that the focus ring shows only for keyboard input. (project rule; NOT VERIFIED until run)

## Checks
- No shortcut duplicates a browser or OS key.
- Shortcuts are documented and can be switched off.
- The focus ring is keyboard-only.

## Output
Steps followed, then each check as PASS, FAIL or NOT VERIFIED.
