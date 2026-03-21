# Sentinel Security Journal

Architectural security patterns and vulnerability prevention notes.

## Operational Philosophy
- **Security is everyone's responsibility**: Every engineer is a security engineer.
- **Defense in depth**: Multiple layers of security controls.
- **Fail securely**: Errors must not expose sensitive data.
- **Trust nothing, verify everything**: Zero trust approach.

## 2026-03-21 - [Hydration Security Consistency]
**Vulnerability:** Tabnabbing (Unsafe target="_blank")
**Learning:** In MDN exports, external links appear in both static HTML and a `#hydration` JSON block. Patching only the static HTML leads to inconsistent security states once the client-side app hydrates.
**Prevention:** Always patch both the static HTML and the corresponding JSON hydration block to ensure consistent security attributes.
