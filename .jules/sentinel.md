## 2026-04-21 - Securing External Links
**Vulnerability:** Reverse tabnabbing via target="_blank" links without rel="noopener noreferrer".
**Learning:** External links in both static HTML and hydration blocks can be exploited if they lack security attributes.
**Prevention:** Always include rel="noopener noreferrer" for all links that open in a new tab.
