
## 2026-05-05 - [Tab-nabbing protection in minified exports]
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"` in both static HTML and JSON-encoded hydration blocks.
**Learning:** In minified files, simple string replacement can be brittle. Using Python's `re.sub` with negative lookaheads is more resilient. Also, security fixes must be applied to both the static HTML and any client-side hydration blocks (often JSON-encoded) to prevent the fix from being reverted by the client-side framework.
**Prevention:** Always scan both static and script-encoded HTML for `target="_blank"`. Use robust regex to add security attributes without duplication.
