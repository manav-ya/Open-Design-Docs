## 2026-05-13 - Tabnabbing in Hydration Blocks
**Vulnerability:** Reverse Tabnabbing (missing `rel="noopener noreferrer"` on `target="_blank"` links).
**Learning:** In minified HTML exports with client-side hydration, the same HTML fragments often exist twice: once in the static body and once as an escaped JSON string in a `<script id="hydration">` block. Security fixes must be applied to both locations to ensure protection persists after the app hydrates.
**Prevention:** When scanning for vulnerabilities in exported static sites, specifically check for escaped HTML patterns (e.g., `target=\"_blank\"`) inside script blocks.
