# Sentinel Mission Journal

## 2026-05-13 - Tabnabbing Vulnerability

**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"`.
**Severity:** High
**Impact:** Malicious sites can gain partial access to the referring page via `window.opener`.
**Fix:** Added `rel="noopener noreferrer"` to all such links in both static HTML and the `#hydration` script block.
**Verification:** Manual inspection and Playwright script.
