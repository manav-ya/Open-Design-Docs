## 2026-06-10 - [Security Enhancement] External Link Protection
**Vulnerability:** External links with `target="_blank"` without `rel="noopener noreferrer"` can lead to tab-nabbing attacks.
**Learning:** MDN exports in this repository often contain external links (like YouTube or Twitter) that lack these security attributes, both in the static HTML and the escaped JSON hydration block.
**Prevention:** Always scan both literal tags and the `#hydration` script block for `target="_blank"` and ensure they are paired with `rel="noopener noreferrer"`.
