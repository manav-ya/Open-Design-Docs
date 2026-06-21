## 2026-06-18 - Reverse Tabnabbing Mitigation and ARIA Improvements

**Vulnerability:** Reverse tabnabbing (OWASP A01:2021) via `target="_blank"` links without `rel="noopener noreferrer"`.

**Learning:** Surgical modification of minified HTML requires careful regex or substring replacement to avoid structural corruption, especially within JSON-encoded hydration blocks where attributes are escaped.

**Prevention:** Always verify `rel="noopener noreferrer"` for all external or new-tab links during security audits and ensure automated linting or security scanners flag missing attributes.
