## 2025-05-14 - Consistency in Icon-Only Button Labels
**Learning:** In this MDN-exported site, the established pattern for accessible icon-only buttons (like the `main-menu-toggle`) is to provide both an `aria-label` and a `title` attribute with identical content. This ensures screen reader accessibility and provides a visual tooltip for mouse users.
**Action:** When adding accessibility features to other icon-only buttons (like the sidebar toggle or backdrop), use both `aria-label` and `title` to maintain consistency with the existing UI patterns.
