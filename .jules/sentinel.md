# 2025-02-20 - Fix Reverse Tabnabbing in MDN Export

## Vulnerability
Several external links with `target="_blank"` were missing `rel="noopener"`. This vulnerability, known as Reverse Tabnabbing, allows the linked page to gain partial access to the parent page via `window.opener`, potentially allowing an attacker to redirect the user to a malicious site.

In this repository, the vulnerability existed in both the static HTML and within the JSON hydration block of the MDN export.

## Learning
Security fixes in MDN-exported repositories must be applied symmetrically to both the static HTML and the internal JSON hydration block. Failure to update the hydration block can result in the vulnerability being re-introduced when the client-side JavaScript "hydrates" the page and replaces the static HTML with content from the JSON block.

Handling multiple levels of escaping in JSON strings requires robust regex patterns. Using backreferences to capture and replicate the specific escaping level (e.g., `\"` vs `\\\"`) ensures that the resulting JSON remains valid and the fix is correctly applied.

## Prevention
Always use `rel="noopener"` (or `rel="noopener noreferrer"`) for links that open in a new tab or window (`target="_blank"`).
When auditing MDN exports, specifically check the content within `<script type="application/json" id="hydration">`.
Automate the detection and patching of these patterns using scripts that handle escaping backreferences.
