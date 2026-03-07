## 2025-05-14 - Securing External Links in MDN Exports
**Vulnerability:** Tab-nabbing (target="_blank" without rel="noopener noreferrer").
**Learning:** In MDN-exported sites, external links often appear twice: once in static HTML and once in a JSON hydration block. Fixing only the static HTML is insufficient as client-side hydration will revert the change.
**Prevention:** Always audit and patch both static HTML markup and the corresponding entries in the #hydration JSON block, ensuring correct escaping for the JSON context.
