## 2024-05-23 - Sidebar Toggle Accessibility
**Learning:** Icon-only buttons in MDN exports like the `sidebar-button` and `backdrop` often lack essential ARIA attributes and labels, making them unusable for screen reader users and providing no visual tooltips for sighted users.
**Action:** Always verify that shell interactive elements have `aria-label`, `title`, and follow the established pattern of including a `.visually-hidden` span for maximum compatibility.
