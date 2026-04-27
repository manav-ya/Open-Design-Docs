## 2026-04-26 - [Structural Integrity in Minified HTML]
**Learning:** When applying accessibility patches to minified HTML exports, simple string replacements can lead to massive content duplication if the search string is not sufficiently unique.
**Action:** Always verify structural integrity by counting key recurring elements (e.g., `<nav>`, `<header>`, `top-level-entry-container`) before and after patching to ensure the DOM structure remains intact.
