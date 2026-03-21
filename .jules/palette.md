# Palette UX Journal

This journal tracks critical UX and accessibility learnings discovered during Palette missions. It focuses on reusable patterns and specific insights gained from improving the user experience.

## 2026-03-21 - Accessible Labels for Icon-Only Buttons
**Learning:** Icon-only buttons without explicit text are inaccessible to screen reader users and can be ambiguous for all users. Adding `aria-label` provides the necessary context for assistive technology, while `title` offers a visual hint on hover.
**Action:** Always verify that every `button` or `a` tag that contains only an icon has a descriptive `aria-label` and ideally a `title`. In minified or large HTML files, use precise string replacement to avoid missing duplicate instances of similar components (e.g., sticky vs. static headers).
