# Sentinel Security Journal

## 2026-06-30 - MDN Hydration Block Security Patching
**Vulnerability:** Reverse tabnabbing in escaped JSON hydration blocks.
**Learning:** MDN static exports contain escaped JSON hydration blocks (`id="hydration"`) which require specific regex patching for security attributes like `rel` to ensure protection persists after client-side hydration.
**Prevention:** Use regex that accounts for escaped quotes (`\"`) when patching attributes within JSON script blocks in minified HTML.
