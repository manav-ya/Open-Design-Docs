## 2026-06-03 - Fixed Reverse Tabnabbing Vulnerability
Vulnerability: Anchor tags with `target="_blank"` were missing `rel="noopener noreferrer"`.
Learning: External links opening in new tabs without proper security attributes can allow the destination page to gain partial access to the opening page via `window.opener`.
Prevention: Always include `rel="noopener noreferrer"` for all external links using `target="_blank"`. In MDN exports, remember to patch both the static HTML and the escaped HTML in the `#hydration` script block to ensure persistence.
