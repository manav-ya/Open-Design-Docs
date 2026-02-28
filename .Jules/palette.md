## 2026-02-28 - [Surgical Patching of MDN Exports]
**Learning:** In minified MDN exports, simple search-and-replace can easily corrupt the DOM if the search string is not unique enough (e.g., matching 'search-button' also matches 'clear-search-button'). Structural integrity must be verified by counting key tags (like <header>) against the original baseline.
**Action:** Use exact tag matches including the closing bracket (e.g., `class="... search-button">`) and verify post-patch tag counts.
