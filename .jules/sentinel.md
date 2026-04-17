## 2026-04-16 - Securing Escaped Links in Hydration Blocks
**Vulnerability:** Reverse tabnabbing via `target="_blank"` links.
**Learning:** Security vulnerabilities can be hidden within minified JSON hydration blocks (`<script type="application/json" id="hydration">`) using different escaping (e.g., `target=\\"_blank\\"`), requiring auditing of both static HTML and application state data.
**Prevention:** Always scan for vulnerabilities in both static content and serialized application state, ensuring appropriate escaping is maintained during patching.
