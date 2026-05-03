## 2026-05-03 - [security improvement]
**Vulnerability:** External links (`target="_blank"`) without `rel="noopener noreferrer"` can allow the opened page to access the original page's `window.opener` object.
**Learning:** Security attributes must be applied to both static HTML and hydration JSON blocks in minified exports.
**Prevention:** Use surgical regex to patch minified HTML without corrupting its structure or duplicating content.
