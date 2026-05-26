## 2026-05-13 - [Tabnabbing in Hydrated MDN Export]
**Vulnerability:** Tabnabbing (missing `rel="noopener noreferrer"`) was present in both standard HTML tags and JSON-encoded HTML strings within a `#hydration` script block.
**Learning:** In this MDN export architecture, client-side hydration relies on a JSON block containing escaped HTML. Patching only the static HTML results in incomplete protection or potential revert after hydration.
**Prevention:** Always perform a global search for target attributes (like `target="_blank"`) and patch both standard HTML and JSON-encoded fragments.
