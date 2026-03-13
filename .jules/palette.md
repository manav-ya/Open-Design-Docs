# Palette Journal

## 2025-01-24: Accessible Icon-Only Buttons
- Pattern: When using icon-only buttons (like a sidebar toggle or a backdrop), always provide both `aria-label` and `title` attributes.
- Rationale: `aria-label` ensures screen readers announce the button's purpose, while `title` provides a visual tooltip for sighted users on hover.
- Example: `<button class="sidebar-button" aria-label="Toggle sidebar" title="Toggle sidebar">`
- Critical Learning: In MDN exports, elements like `.sidebar-button` and `.backdrop` often lack these descriptive attributes, which is a significant accessibility gap.
