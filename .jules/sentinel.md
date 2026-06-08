## 2026-06-07 - Fix Reverse Tabnabbing in index.html
Vulnerability: Several <a> tags with target="_blank" were missing rel="noopener noreferrer", both in literal HTML and within the JSON-encoded #hydration block.
Learning: MDN exports can contain external links in multiple formats (static and hydrated) that both require security attributes to prevent window.opener hijacking.
Prevention: Always scan both static HTML and script-based hydration blocks for target="_blank" and ensure corresponding security attributes are present.
