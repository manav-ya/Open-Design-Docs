# Palette UX Journal

This journal tracks critical UX and accessibility learnings from my missions.


## 2025-05-14 - ARIA labels for icon-only buttons in minified exports
**Learning:** Icon-only buttons (like sidebar toggles) in exported static sites often lack descriptive text, making them inaccessible to screen readers. In minified files, surgical replacement using Python is more reliable than standard regex to avoid accidental duplication or corruption.
**Action:** Always verify icon-only buttons for missing ARIA labels and use minimal string replacement to patch minified HTML while maintaining structural integrity.
