## 2026-04-21 - Secure External Links
**Vulnerability:** External links using `target="_blank"` were missing `rel="noopener noreferrer"`, exposing the site to reverse tabnabbing.
**Learning:** Even in static exports, automated tools or manual inspection must verify that all external links are secured to prevent security risks for users.
**Prevention:** Use automated scripts or linting rules to ensure all `target="_blank"` links include `rel="noopener noreferrer"`.
