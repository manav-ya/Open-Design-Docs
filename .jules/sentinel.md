## 2026-05-29 - Tabnabbing in Hydration Block
**Vulnerability:** Reverse Tabnabbing (target="_blank" without rel="noopener noreferrer") inside JSON-encoded HTML strings in the #hydration script block.
**Learning:** Security scanners often miss vulnerabilities inside script tags containing JSON data; always manually scan and patch JSON-encoded fragments for missing attributes.
**Prevention:** To ensure security fixes persist through client-side hydration in this repository, any modifications to anchor tags in index.html must be manually replicated within the escaped HTML strings located in the #hydration script block.
