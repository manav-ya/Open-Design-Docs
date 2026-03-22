# Sentinel Security Journal

This journal tracks architectural security patterns, vulnerability prevention notes, and critical security learnings discovered during Sentinel missions.

## 2026-03-21 - [HIGH] Fix tabnabbing on external links
**Severity:** High
**Vulnerability:** Tabnabbing (Reverse Tabnabbing)
**Impact:** Attackers can control the parent page by redirecting it to a malicious site.
**Fix:** Added rel="noopener noreferrer" to all target="_blank" links in both static HTML and #hydration JSON block.
**Verification:** Verified rel attribute presence in static HTML and after hydration using Playwright.
