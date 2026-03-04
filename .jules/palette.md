## 2024-03-04 - Surgical Patching of Minified HTML
**Learning:** When patching minified HTML files that contain massive single lines, traditional line-based diff tools or imprecise regex can lead to content truncation or massive, unreviewable diffs. String-based `replace()` with unique, specific patterns is safer and preserves the file's integrity.
**Action:** Use specific, unique string patterns for replacement in minified files and always verify file size/integrity post-patch.
