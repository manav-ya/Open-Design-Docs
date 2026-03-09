## 2025-05-14 - Redundant visually-hidden removal
**Learning:** Removing redundant `<span class="visually-hidden">` elements from buttons that already have `aria-label` and `title` prevents double-announcement in some screen readers and keeps the DOM clean.
**Action:** Always check if a button already has an accessible name through attributes before adding or keeping visually-hidden text.
