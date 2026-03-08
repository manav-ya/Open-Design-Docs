# Sentinel Security Journal
## 2023-10-27 - External Link Security
**Vulnerability:** External links (target="_blank") without rel="noopener noreferrer" can lead to tab-nabbing attacks.
**Learning:** MDN exports often duplicate content in a hydration JSON block, requiring security fixes to be applied in both static HTML and JSON to be persistent.
**Prevention:** Use automated scripts to audit and inject security attributes into all external links across all content contexts.
