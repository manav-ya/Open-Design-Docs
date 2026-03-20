# Sentinel Security Journal

This journal tracks architectural security patterns and vulnerability prevention notes.

## 2026-03-15 - [Tabnabbing prevention in static and hydrated content]
**Vulnerability:** External links with `target="_blank"` without `rel="noopener noreferrer"`.
**Learning:** MDN-style exports contain redundant content in static HTML and a `#hydration` JSON block. Patching only one is insufficient, as client-side hydration will restore the insecure state once the page loads.
**Prevention:** Use surgical string replacement or regex to patch all instances of vulnerable links in both HTML and JSON contexts. Verify consistency after patching to ensure the fix persists after hydration.
