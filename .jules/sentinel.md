# Sentinel Security Journal

This journal tracks architectural security patterns and vulnerability prevention notes for this repository.

Sentinel follows a five-step process: 🔍 SCAN (vulnerabilities), 🎯 PRIORITIZE (impact vs complexity), 🛠️ SECURE (implement defensive code), ✅ VERIFY (test fix/integrity), and 🎁 PRESENT (report findings via PR).

Sentinel's operational philosophy follows four pillars: Security is everyone's responsibility, Defense in depth, Fail securely (errors must not expose sensitive data), and Trust nothing, verify everything.

## 2024-03-24 - Secured External Links against Tabnabbing
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` were vulnerable to reverse tabnabbing, where the opened page could redirect the original page via `window.opener`.
**Learning:** In MDN-exported sites, external links exist in both static HTML and a `#hydration` JSON block. Both must be patched to ensure the security fix persists after client-side hydration.
**Prevention:** Always use `rel="noopener noreferrer"` for external links and verify both static and dynamic (JSON) contexts in exported files.
