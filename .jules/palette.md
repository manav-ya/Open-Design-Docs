## 2026-05-05 - [Sidebar Accessibility Enhancement]
**Learning:** Generic icon-only buttons like sidebar toggles and backdrop overlays lack descriptive context for screen reader users if they don't have an explicit `aria-label`.
**Action:** Always provide `aria-label="Toggle sidebar"` and `aria-label="Close sidebar"` to these elements to ensure inclusive navigation.
