## 2026-04-24 - Secure External Links
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` can expose the site to tab-napping attacks.
**Learning:** Both static HTML and escaped JSON in script blocks need to be secured to ensure all links are safe.
**Prevention:** Always use `rel="noopener noreferrer"` for any link that opens in a new tab.
