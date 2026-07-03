## 2026-06-30 - Missing ARIA labels in MDN exports
**Learning:** Structural UI toggles like 'sidebar-button' and 'backdrop' in MDN exports are frequently icon-only buttons missing aria-labels, which fails accessibility standards for screen readers.
**Action:** Always check for 'sidebar-button' and 'backdrop' classes in index.html and ensure they have descriptive aria-labels.
