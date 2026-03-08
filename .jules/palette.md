# Palette Accessibility Journal
## 2023-10-27 - Button Accessibility Enhancement
**Learning:** Icon-only buttons without explicit accessible names (aria-label) or descriptions (title) are inaccessible to screen reader users. Redundant visually-hidden text within buttons that already have aria-labels can cause double-announcement.
**Action:** Always provide aria-label and title for icon-only buttons and remove redundant visually-hidden spans if aria-label is present.
