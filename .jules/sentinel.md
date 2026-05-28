## 2026-05-27 - Securing Hydrated External Links
**Vulnerability:** External links in MDN export missing `rel="noopener noreferrer"`.
**Learning:** In this repository, changes to anchor tags in the main HTML must be replicated in the `#hydration` JSON script block to ensure security attributes persist after client-side hydration.
**Prevention:** Always scan both the HTML body and the `#hydration` script block for insecure patterns.
