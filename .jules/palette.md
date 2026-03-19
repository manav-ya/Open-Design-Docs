# Palette UX Journal

This journal tracks critical UX and accessibility learnings discovered during the mission.


## 2026-03-15 - Accessible Navigation Controls in MDN Exports

**Learning:** Static HTML exports from MDN frequently include icon-only buttons (like sidebar toggles and backdrops) that lack 'aria-label' or 'title' attributes. While they may have inner '<span class="visually-hidden">' elements, adding explicit 'aria-label' and 'title' ensures better screen reader compatibility and provides visual hints (tooltips) for sighted users.

**Action:** Always check navigation-related buttons in MDN exports and add both 'aria-label' and 'title' for comprehensive accessibility and UX support.
