## 2026-06-05 - [HIGH] Fix reverse tabnabbing vulnerability
**Vulnerability:** Links using target="_blank" without rel="noopener noreferrer" were found in both static HTML and hydration JSON.
**Learning:** Security audits must scan both static content and serialized/escaped content within script tags (like hydration blocks).
**Prevention:** Use automated linting or surgical patching scripts that account for different encoding formats (literal and escaped).
