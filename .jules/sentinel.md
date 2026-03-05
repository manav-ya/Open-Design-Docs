## 2023-10-27 - [Fix Insecure External Links]
**Vulnerability:** External links with \`target="_blank"\` missing \`rel="noopener noreferrer"\`.
**Learning:** In MDN exports, these links can be duplicated inside the \`#hydration\` JSON block. If only the static HTML is patched, the fix might be reverted upon hydration.
**Prevention:** Always audit and patch both static HTML and hydration JSON blocks for security-sensitive attributes.
