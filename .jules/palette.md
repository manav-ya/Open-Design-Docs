## 2026-06-25 - Missing ARIA labels on icon-only buttons in MDN export
**Learning:** The minified MDN export often contains icon-only buttons (like `sidebar-button` and `backdrop`) that lack descriptive `aria-label` attributes, making them inaccessible to screen reader users who only hear "button". In this specific repository structure where only the export is available, these must be patched directly.
**Action:** Identify `button` elements that contain only `span` icons and no visible text, and inject appropriate `aria-label` attributes.
