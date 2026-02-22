## 2024-06-05 - Accessible Sidebar Toggles in Static Exports
**Learning:** Static HTML exports may omit critical accessibility attributes on shell components like sidebar toggles and backdrops. These require manual injection of `aria-label`, `aria-controls`, `aria-expanded`, and `title` to ensure they are discoverable and usable by screen reader users.
**Action:** Audit all toggle-like buttons in static exports and ensure they match the accessibility pattern of the primary navigation menu.
