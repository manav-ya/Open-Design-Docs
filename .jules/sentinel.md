# Sentinel Journal

## 2026-04-21 - Securing Links in Hydration JSON
**Vulnerability:** Reverse Tabnabbing (target="_blank" without rel="noopener noreferrer") embedded within escaped JSON in a <script id="hydration"> block.
**Learning:** Security audits must extend beyond static HTML to include application state data and hydration blocks, which may contain escaped HTML strings that become active in the DOM.
**Prevention:** Use automated scanning or surgical regex patching that targets both literal and escaped HTML link patterns to ensure defense-in-depth across the entire document.
