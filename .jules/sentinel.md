## 2026-05-13 - [Reverse Tabnabbing Mitigation]
**Vulnerability:** Reverse tabnabbing via `target="_blank"` links without `rel="noopener noreferrer"`.
**Learning:** External links can gain partial access to the source window via `window.opener`, allowing for phishing attacks.
**Prevention:** Always include `rel="noopener noreferrer"` for any link with `target="_blank"`, including those embedded in JSON-encoded HTML fragments.
