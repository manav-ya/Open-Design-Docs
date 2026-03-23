# Sentinel Security Journal
Architectural security patterns and vulnerability prevention notes.

## 2026-03-23 - Securing Hydration JSON
**Vulnerability:** External links in static HTML were secured with rel="noopener noreferrer", but corresponding links in the #hydration JSON block were not.
**Learning:** Client-side hydration can overwrite static HTML with un-secured content if the JSON state is not patched consistently with the HTML.
**Prevention:** Always patch both the static HTML and the #hydration JSON block in MDN-exported sites.
