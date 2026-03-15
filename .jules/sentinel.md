# Sentinel Journal

## 2026-03-15: Securing External Links in Hybrid MDN Exports
MDN exports can contain external links in both static HTML and hydration JSON blocks. To prevent tabnabbing, 'rel="noopener noreferrer"' must be applied consistently across both contexts. Using a targeted Python script for surgical replacement is more reliable than multi-layer escaping with standard regex, ensuring that even links within escaped JSON strings are secured without corrupting the file structure.
