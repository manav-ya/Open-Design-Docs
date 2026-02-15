## 2025-02-15 - Protecting MDN exports from reverse tabnabbing
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"`.
**Learning:** In MDN-exported sites, content is duplicated in a JSON hydration block. Links within this JSON use escaped quotes (e.g., `\"`). Patching only the HTML is insufficient as the client-side hydration will overwrite the DOM with vulnerable links. Surgical regex that accounts for escaping levels (using backreferences) is necessary to ensure both the static HTML and the dynamic state are secured without corrupting the JSON structure.
**Prevention:** Use a security audit script that checks for `target="_blank"` in both raw HTML and within `<script type="application/json" id="hydration">` blocks.
