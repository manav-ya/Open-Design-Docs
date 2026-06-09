## 2026-06-09 - Reverse Tabnabbing Vulnerability
Vulnerability: Links with target="_blank" were missing rel="noopener noreferrer", allowing potential window.opener hijacking.
Learning: MDN exports may contain links both in literal HTML and escaped within JSON hydration blocks.
Prevention: Use automated scripts to scan both literal and escaped HTML attributes for security compliance.
