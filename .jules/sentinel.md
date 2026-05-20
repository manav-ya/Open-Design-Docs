## 2026-05-13 - JSON-Encoded Link Protection
**Vulnerability:** External links (`target="_blank"`) within JSON-encoded script blocks (e.g., `#hydration` data) lacked `rel="noopener noreferrer"`.
**Learning:** Security scanners often miss vulnerabilities inside script tags containing JSON data. If this data is later hydrated into the DOM, it can introduce security risks.
**Prevention:** Always scan and patch JSON-encoded HTML fragments for missing security attributes using appropriate escaping (e.g., `rel=\\"noopener noreferrer\\"`).
