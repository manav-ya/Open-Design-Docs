# Palette UX Journal
A journal to track critical UX and accessibility learnings.

## 2026-03-26 - [Aria labels for icon-only buttons]
**Learning:** Icon-only buttons in minified MDN exports often lack ARIA labels and title attributes, which are essential for accessibility and tooltips. Adding these along with a visually-hidden span ensures consistent screen reader support across browsers.
**Action:** When patching minified HTML, use high-reliability string replacements to add aria-label, title, and <span class="visually-hidden"> to all functional icon-only controls.
