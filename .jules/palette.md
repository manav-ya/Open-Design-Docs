## 2026-05-31 - Add ARIA labels to icon-only buttons

Learning: Icon-only buttons without explicit text or labels are inaccessible to screen reader users as they provide no context for the button's function.

Action: Implement aria-label attributes for all interactive elements that lack visible text, ensuring labels like "Open sidebar" or "Toggle article actions" are descriptive and concise. Avoid redundant "title" attributes if they mirror the aria-label.
