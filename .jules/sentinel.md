# Sentinel Security Journal

## 2026-06-30 - Mitigating Reverse Tabnabbing in MDN Exports
**Vulnerability:** Reverse tabnabbing via `target="_blank"` links missing `rel="noopener noreferrer"`.
**Learning:** In MDN exports, these vulnerabilities exist both in the static HTML and within escaped JSON strings in the `<script id="hydration">` block, requiring multiple patching strategies.
**Prevention:** Always audit both static tags and hydration script content for link attributes.
