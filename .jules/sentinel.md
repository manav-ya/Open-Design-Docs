# Sentinel Security Journal

This journal tracks architectural security patterns and vulnerability prevention notes for the Open Design Docs project.

## 2026-03-23 - Initialized Sentinel Journal
**Vulnerability:** N/A
**Learning:** Initializing the security journal to track project-specific security patterns.
**Prevention:** N/A

## 2026-03-23 - Consistency in Static and Hydrated Content
**Vulnerability:** Tabnabbing via `target="_blank"` without `rel="noopener noreferrer"`.
**Learning:** MDN-exported sites often contain content in both static HTML and a `#hydration` JSON block. Patching only one can lead to inconsistent security postures after client-side hydration occurs, potentially re-introducing vulnerabilities.
**Prevention:** Always identify and patch external links in both static markup and the hydration JSON block to ensure security attributes persist after the page becomes interactive.
