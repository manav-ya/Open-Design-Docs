## 2023-10-27 - [Accessible Icon-only Buttons]
**Learning:** Icon-only buttons in the MDN UI (like sidebar toggle, search buttons) need both \`aria-label\` and \`title\` to provide an accessible name and a visual tooltip. Duplicating the label in a \`.visually-hidden\` span is redundant and can cause double-announcement.
**Action:** Assign both \`aria-label\` and \`title\` to icon-only buttons and remove redundant \`.visually-hidden\` spans containing the same text.
