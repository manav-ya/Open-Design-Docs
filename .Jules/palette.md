## 2026-04-05 - Accessibility in Minified HTML
**Learning:** Surgical string replacements are safer than regex when dealing with minified HTML containing complex escaping.
**Action:** Use direct string replacement or careful regex escaping for minified files to avoid triple-escaping or duplicating attributes.
