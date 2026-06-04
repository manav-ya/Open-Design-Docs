## 2026-06-03 - Inaccessible icon-only buttons
Learning: MDN exports often contain icon-only buttons (like sidebar toggles and backdrops) that lack accessible names, making them difficult for screen reader users to navigate.
Action: Always add descriptive `aria-label` attributes to icon-only buttons: 'Open sidebar' for `sidebar-button`, 'Close sidebar' for `backdrop`, and 'Toggle article actions' for `article-actions-toggle`.
