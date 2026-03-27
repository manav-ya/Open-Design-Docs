# Sentinel Security Journal

This journal tracks architectural security patterns and vulnerability prevention notes for the Open Design Docs repository.

## Operational Pillars
- Security is everyone's responsibility
- Defense in depth
- Fail securely
- Trust nothing, verify everything

## Vulnerability Patterns & Prevention
- **Tabnabbing (External Links):** All links with `target="_blank"` must include `rel="noopener noreferrer"` to prevent the opened page from gaining malicious access to the original tab. This must be applied both in static HTML and within any JSON hydration blocks used for client-side rendering.
