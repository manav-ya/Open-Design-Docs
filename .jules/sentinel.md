## 2026-06-18 - Fix Reverse Tabnabbing in MDN Export

**Vulnerability:** Missing `rel="noopener noreferrer"` on links with `target="_blank"`, exposing users to reverse tabnabbing attacks.

**Learning:** Minified MDN exports may contain `target="_blank"` both in static HTML and within escaped JSON in a hydration script. Both need to be patched.

**Prevention:** Always verify all occurrences of `target="_blank"` in both literal and escaped contexts when auditing MDN exports.
