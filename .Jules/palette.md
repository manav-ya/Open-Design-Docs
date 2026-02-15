## 2025-05-14 - Improve Accessibility of Icon-only Buttons in MDN Export

**Learning:** Icon-only buttons, such as sidebar toggles and search buttons, are often implemented without sufficient accessibility attributes in large-scale exports. Accessibility standards require all icon-only buttons to include `aria-label`, `title` attributes, and a `visually-hidden` span containing descriptive text to ensure they are usable by screen reader users and provide hover feedback for all users.

**Action:** Audit all `<button>` elements that do not contain visible text. Ensure they have an `aria-label` and `title` that clearly describe the button's action. Additionally, insert a `visually-hidden` span inside the button to provide a fallback for various assistive technologies.
