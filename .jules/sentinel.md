## 2026-04-29 - Secured target="_blank" Links in MDN Export
**Vulnerability:** External links using `target="_blank"` were missing `rel="noopener noreferrer"`, exposing users to tab-nabbing attacks.
**Learning:** In minified HTML exports with client-side hydration, security fixes must be applied to both the static HTML tags and the JSON-encoded content within the hydration script block (`#hydration`) to prevent the fix from being reverted by the frontend framework.
**Prevention:** Implement surgical patching scripts that use distinct regex patterns for standard HTML and escaped JSON attributes (`target=\\"_blank\\"`).
