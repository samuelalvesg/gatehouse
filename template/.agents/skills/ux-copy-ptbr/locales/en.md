# Locale en (draft)

Status: **draft, not validated.** No external source was consulted for this file. Review it before using it as a reference.

## Mechanics
- Sentence case for labels, buttons and menu items, unless the product uses title case everywhere; pick one and keep it on every screen.
- No trailing period on titles, labels, links and buttons, unless the label has more than one sentence.
- Avoid exclamation marks.
- Use the same word for the same concept across screens.

## Tone
- Address the user as "you". Do not mix first and second person in one sentence.
- Short sentences, one idea each. Lead with what the user wants to do, then add the detail they need.
- Use plain words; avoid jargon.
- Describe behavior in the present tense.
- Name a control by its label only: "Tap Save", not "Tap the Save button".

## Components
- **Button**: verb + clear result ("Save changes", "Create team"). Avoid bare "OK" or "Submit" when the result is not obvious.
- **Error**: what happened + why (if it helps) + what to do next. Never show stack traces, exception codes or internal details.
- **Empty state**: what the screen is + why it is empty + how to start. One main action.
  The text depends on the reason (first use, filter with no result, all done, no permission, load failure). One tone per product; humour never in errors or sensitive subjects. Do not repeat the sentence in the button.
- **Confirmation**: name the action and its consequence ("Delete 3 files? This cannot be undone."). Buttons: "Delete files" and "Cancel".
- **Loading**: say what is happening; do not promise an exact time.
- **Screen titles**: short noun or question.

## Size
- Plan for line wrapping and test on narrow screens.
