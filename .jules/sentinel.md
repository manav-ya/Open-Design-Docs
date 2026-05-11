## 2026-05-05 - [Reverse Tabnabbing Protection in Minified Exports]
**Vulnerability:** External links (`target="_blank"`) missing `rel="noopener noreferrer"` attributes, leading to potential tabnabbing and referrer leakage.
**Learning:** In minified MDN exports, external links can exist both as static HTML and as escaped strings within a JSON `#hydration` block. Both must be patched to ensure full security coverage.
**Prevention:** Use regex-based patching with negative lookaheads to safely apply security attributes to both standard and JSON-encoded HTML fragments without causing duplication or hydration mismatches.
