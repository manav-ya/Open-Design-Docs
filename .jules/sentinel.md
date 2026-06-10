## 2026-06-09 - Mitigation of reverse tabnabbing
Vulnerability: Missing `rel="noopener noreferrer"` on `target="_blank"` links.
Learning: MDN exports may contain links with `target="_blank"` that lack security attributes, both in static HTML and within JSON-encoded HTML strings in the hydration block.
Prevention: Always scan for `target="_blank"` patterns and ensure they are accompanied by `rel="noopener noreferrer"`, including escaped versions in script blocks.
