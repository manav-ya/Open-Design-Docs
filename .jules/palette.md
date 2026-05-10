## 2026-05-05 - [Sidebar Accessibility]
**Learning:** Icon-only buttons like sidebar toggles and backdrops often lack descriptive text for screen readers. In minified exports, these buttons can be identified by their specific class names (e.g., .sidebar-button, .backdrop).
**Action:** Always ensure icon-only buttons have an aria-label and, where appropriate, a title for hover feedback. Use surgical patching in minified files to avoid structural duplication.
