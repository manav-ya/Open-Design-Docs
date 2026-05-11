## 2026-05-05 - Missing Security Attributes on External Links
**Vulnerability:** External links (`target="_blank"`) were missing the `rel="noopener noreferrer"` attribute, potentially exposing the site to reverse tabnabbing attacks.
**Learning:** Legacy or minified exports may lack modern security defaults for cross-origin navigation.
**Prevention:** Always verify that automated export tools or manual link additions include mandatory security attributes for external targets.
