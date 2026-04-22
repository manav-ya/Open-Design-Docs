## 2026-04-21 - Reverse Tabnabbing in Static and Hydrated Content
**Vulnerability:** External links (`target="_blank"`) missing `rel="noopener noreferrer"` attributes, found in both static HTML and the `#hydration` JSON script block.
**Learning:** Security audits must cover both the rendered HTML and application state data (like JSON hydration blocks) as vulnerabilities can be mirrored or independently present in both. Static analysis that only checks HTML tags might miss vulnerabilities that manifest once the application hydrates.
**Prevention:** Implement surgical patching using Python regex with negative lookaheads to ensure security attributes are added to all instances where they are missing, across all file sections.
