## 2026-05-13 - Add rel="noopener noreferrer" to external links
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` could allow the destination page to gain partial access to the source page via `window.opener`.
**Learning:** Some links in the MDN export were missing these security attributes, which is a common oversight in legacy content or manual HTML exports.
**Prevention:** Always use `rel="noopener noreferrer"` for any link that opens in a new tab/window (`target="_blank"`).
