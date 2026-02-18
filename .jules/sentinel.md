## 2024-05-24 - Fix Reverse Tabnabbing in MDN Export

**Vulnerability:**
Multiple external links with `target="_blank"` were missing `rel="noopener noreferrer"`. This included both server-rendered HTML and content within the JSON hydration block. This vulnerability (Reverse Tabnabbing) allows a linked page to potentially take control of the original tab via `window.opener`.

**Learning:**
MDN exports contain a JSON hydration block that replicates much of the page content. Security fixes must be applied to both the HTML and the JSON block to ensure consistency after client-side hydration. Using a targeted Python regex that handles varying levels of character escaping is essential for surgical patching of these blocks.

**Prevention:**
Always use `rel="noopener noreferrer"` for external links that open in a new tab. When working with MDN-exported content, implement automated checks or patching scripts that cover both static HTML and the `application/json` hydration script.
