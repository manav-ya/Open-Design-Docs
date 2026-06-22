## 2026-06-21 - Patching escaped HTML in JSON hydration blocks
**Vulnerability:** Reverse tabnabbing (OWASP A01:2021) via `target="_blank"` missing `rel="noopener noreferrer"`.
**Learning:** In MDN exports, some UI components are encoded within a JSON-encoded `#hydration` script block. Attributes within these strings are single-escaped (e.g., `target=\"_blank\"`). If these are not patched alongside the static HTML, the vulnerability persists after the client-side hydration occurs.
**Prevention:** Always scan for both literal and escaped HTML patterns in minified files. When patching, ensure the added attributes match the escaping level of the surrounding context.
