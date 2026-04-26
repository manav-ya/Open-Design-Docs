## 2026-04-26 - Securing External Links in Minified Hydration Blocks
**Vulnerability:** External links (`target="_blank"`) in the MDN export's `#hydration` JSON block lacked `rel="noopener noreferrer"`, making them vulnerable to tab-nabbing during client-side hydration.
**Learning:** Security fixes applied only to static HTML can be reverted by client-side hydration if the underlying JSON data used to bootstrap the app is not also patched.
**Prevention:** Always inspect and surgically patch security attributes within script tags containing minified JSON/HTML data used for hydration.
