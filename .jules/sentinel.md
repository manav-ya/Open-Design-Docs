## 2026-04-21 - Securing External Links in Hydrated State
**Vulnerability:** Reverse Tabnabbing (missing `rel="noopener noreferrer"` on `target="_blank"` links).
**Learning:** Security vulnerabilities can be embedded within minified JSON hydration blocks (`<script type="application/json" id="hydration">`), requiring auditing of both static HTML and application state data.
**Prevention:** Use automated scripts or linting rules that scan for `target="_blank"` in all serializable formats (HTML, JSON, etc.) and enforce the presence of security attributes.
