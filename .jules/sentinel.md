## 2026-04-26 - [Reverse Tabnabbing in Hydration Block]
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"`.
**Learning:** This codebase uses a `#hydration` script block containing minified HTML as a JSON string. Securing only the static HTML is insufficient as client-side hydration would revert the links to their unsecured state.
**Prevention:** When patching HTML in this project, always check for and update corresponding fragments within the `#hydration` JSON block.
