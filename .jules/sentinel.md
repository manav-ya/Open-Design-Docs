## 2026-04-21 - Securing External Links in Minified HTML and JSON

**Vulnerability:** External links (`target="_blank"`) in both static HTML and a JSON hydration block were missing `rel="noopener noreferrer"`, exposing the site to reverse tabnabbing.

**Learning:** Vulnerabilities can be hidden within minified JSON state inside `<script>` tags, requiring auditing and patching of both the UI and the application state.

**Prevention:** Use automated scanners that inspect both DOM and script contents for insecure link patterns, and apply surgical patches that account for escaping in different contexts.
