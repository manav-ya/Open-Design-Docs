## 2026-05-13 - [Hardening External Links in Minified MDN Exports]
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"`, exposing users to reverse tab-napping.
**Learning:** In these minified MDN exports, external links exist both as rendered HTML and as escaped strings within a `#hydration` JSON script block. Fixing only the HTML is insufficient if the page is hydrated on the client side.
**Prevention:** Use regex-based search and replace that targets both standard HTML attributes and escaped JSON attributes (`target=\\"_blank\\"`) to ensure consistent security across static and dynamic states.
