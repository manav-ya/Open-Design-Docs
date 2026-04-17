## 2026-04-16 - Securing Links in Hydration Blocks
**Vulnerability:** Reverse tabnabbing (missing `rel="noopener noreferrer"`) in links embedded within JSON hydration blocks.
**Learning:** Security audits of static exports must include `#hydration` or similar script blocks where HTML is stored as escaped strings. These links can bypass simple static HTML scanners if they only look for unescaped `target="_blank"`.
**Prevention:** Use specialized scripts to scan for both static and escaped occurrences (`target=\"_blank\"`) of insecure links. Ensure surgical replacements account for the specific escaping used in the JSON block to maintain valid syntax.
