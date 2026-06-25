# Palette Mission Journal: Open Design Docs

## Project Context
- **Target:** `index.html` (MDN export)
- **Baseline Size:** ~113,645 bytes
- **Line Count:** 504 lines

## UX & Accessibility Learnings
- **Sidebar Pattern:** The MDN export uses a `sidebar-button` and a `backdrop` button to control the sidebar. These are icon-only buttons and require explicit `aria-label` attributes for screen readers.
- **Languages Switcher:** The `languages-switcher-button` contains visible text ('English (US)') and is not strictly icon-only, though it has an icon.
- **Search Buttons:** `clear-search-button` and `search-button` use visually-hidden spans for their accessible names.

## Project-Specific Patterns
- **Hydration Block:** External links exist in both static HTML and a JSON-encoded `#hydration` script block. Both must be patched for security (e.g., `rel="noopener noreferrer"`).
- **Attribute Escaping:** Attributes inside the hydration block are escaped (e.g., `target=\"_blank\"`).
