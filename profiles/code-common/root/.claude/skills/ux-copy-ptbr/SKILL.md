---
name: ux-copy-ptbr
description: "UI copy guidelines, with Brazilian Portuguese (pt-BR) as the default locale: buttons, errors, empty states, confirmation dialogs, capitalization, punctuation and a human tone. Use when writing or reviewing user-facing text in pt-BR; other locales use their own file in locales/."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.
# Process

1. Load the locale file for the text's language (`locales/pt-BR.md` for pt-BR, `locales/en.md` for English, which is a draft and not validated).
2. Review each text against the locale rules and against its component type (button, error, empty state, confirmation).
3. Return the result in the output format below.

# Code
- Identifiers and localization keys stay in English (`user_profile.save_changes_button`).
- Visible values go in the locale language, in the project's localization files.
- Before creating a text file, check the mechanism the package already uses (`intl`, a strings file).
- One term per concept: use the word the screen already uses, and check the project glossary first (project rule).

# Output format
`ELEMENT | text | note`

Give at most three alternatives, and only when tone is the user's decision. The locale file holds example rows.
