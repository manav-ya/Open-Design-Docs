# 2026-02-19 - Fix Reverse Tabnabbing Vulnerability in MDN Export

## Vulnerability
Several <a> tags with target="_blank" were missing the rel="noopener noreferrer" attribute. This vulnerability, known as reverse tabnabbing, allows a linked page to gain partial access to the original page's window.opener object, potentially leading to phishing attacks or unauthorized redirection.

## Learning
In MDN-exported sites, security fixes must be applied to both the static HTML and the internal JSON hydration block. If only the static HTML is patched, the vulnerability can be re-introduced during client-side hydration. Managing escaped characters (like \") within the JSON block requires careful regex patterns to ensure symmetric and correct replacement.

## Prevention
Always use rel="noopener noreferrer" for any links that use target="_blank". When working with static exports that include hydration mechanisms, verify that security attributes are consistently applied across both the rendered HTML and the data used for hydration.
