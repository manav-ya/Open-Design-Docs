## 2025-05-14 - Improve sidebar accessibility and search usability
**Learning:** Icon-only buttons without explicit labels (ARIA or visually hidden text) are inaccessible to screen reader users. Additionally, placeholders consisting only of whitespace characters provide no value to sighted users and fail to indicate the purpose of an input field.
**Action:** Always provide `aria-label` and `title` for icon-only buttons, and use descriptive placeholders for input fields.
