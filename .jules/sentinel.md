## 2024-05-24 - [Reverse Tabnabbing in MDN Exports]
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"`.
**Learning:** MDN exports contain links in both static HTML and a large JSON hydration block. Security fixes must be applied to both to be effective.
**Prevention:** Use a refined patching script that handles both HTML and escaped JSON contexts with negative lookaheads to avoid attribute duplication.
