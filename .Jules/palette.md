## 2025-05-15 - Enhancing Accessibility for Icon-only Buttons
**Learning:** Adding both `aria-label` and `title` to icon-only buttons ensures both screen reader accessibility and visual tooltips for mouse users, following the established pattern in this MDN-exported site. Removing redundant `.visually-hidden` spans prevents double-announcements.
**Action:** When encountering icon-only buttons (like search or menu toggles), always apply the dual attribute pattern (`aria-label` + `title`) and ensure no redundant hidden text is present within the button.
