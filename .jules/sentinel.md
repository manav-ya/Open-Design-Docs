## 2026-04-18 - Securing Hybrid Content (HTML + JSON Hydration)
**Vulnerability:** Reverse tabnabbing via `target="_blank"` links lacking `rel="noopener noreferrer"`, found in both static HTML and escaped JSON within a `<script id="hydration">` block.
**Learning:** Security audits of static exports must include JSON hydration blocks. Automated patching requires regex with negative lookaheads (e.g., `(?! rel="noopener)`) to safely inject attributes into minified, multi-context files without duplicating existing security headers.
**Prevention:** Use build-time linting (e.g., `eslint-plugin-jsx-a11y` or custom HTML linters) that specifically scans `<script>` blocks containing template data, and prefer centralized link generation logic that enforces security attributes by default.
