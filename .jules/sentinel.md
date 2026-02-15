# 2025-05-14 - Fix Reverse Tabnabbing Vulnerability in MDN Export

## Vulnerability
Several links in the MDN export used `target="_blank"` without `rel="noopener noreferrer"`. This could allow a malicious linked page to redirect the original page to a phishing site using `window.opener`. This vulnerability existed in both the static HTML and the escaped JSON hydration data.

## Learning
MDN exports use client-side hydration. Security fixes must be applied to both the static HTML and the escaped JSON hydration block to ensure that the vulnerability is not reintroduced when the client-side JavaScript hydrates the page. Using Python's `re.sub` with robust regex is an effective way to perform surgical updates on large, minified artifacts.

## Prevention
Always use `rel="noopener noreferrer"` for any link that uses `target="_blank"`. In projects with static exports and client-side hydration, audit both the HTML and any data blocks that contain HTML strings. Use automated scripts to ensure consistency across all representations of the same content.
