## 2026-04-26 - Securing External Links in Hybrid Static/Hydrated Pages
**Vulnerability:** External links (`target="_blank"`) missing `rel="noopener noreferrer"` attributes, exposing users to potential tab-nabbing attacks.
**Learning:** In MDN-style exports, links often exist in two places: the static HTML for initial render and a `#hydration` JSON block for client-side interactivity. Securing only the static HTML is insufficient as client-side hydration can overwrite the secured elements with insecure ones from the JSON state.
**Prevention:** Always audit and patch both static markup and hydration script blocks. Use surgical replacement or regex with negative lookaheads to ensure `rel="noopener noreferrer"` is added only where missing, preventing attribute duplication.
