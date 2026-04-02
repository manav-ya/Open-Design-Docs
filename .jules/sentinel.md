## 2026-04-02 - [Securing Hydrated Links]
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"` in both static HTML and JSON hydration blocks.
**Learning:** In MDN exports, some content is rendered statically while other parts are hydrated from a JSON block (e.g., `#hydration`). Securing only the static HTML is insufficient as the hydrated content will overwrite it or be added later without the security attributes. JSON-escaped strings (like `target=\"_blank\"`) must also be patched.
**Prevention:** Always search for both standard HTML attributes and their escaped counterparts in scripts/JSON blocks when patching MDN-style exports.
