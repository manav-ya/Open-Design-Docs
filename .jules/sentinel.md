## 2025-05-14 - Target Blank Tabnabbing Prevention
**Vulnerability:** External links with `target="_blank"` lacked `rel="noopener noreferrer"`.
**Learning:** Without these attributes, the opened page can access the original window object via `window.opener`, potentially leading to phishing attacks (tabnabbing).
**Prevention:** Automatedly scan and patch both static HTML and hydration JSON blocks for insecure external links.
