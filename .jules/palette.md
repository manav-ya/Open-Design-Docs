## 2026-06-30 - Enhanced Toggle Accessibility
**Learning:** For UI toggles such as sidebar or menu buttons, an `aria-label` alone is insufficient for a good screen reader experience. Including `aria-expanded` and `aria-controls` is critical to inform users about the state of the component and which element is being manipulated.
**Action:** Always check for existing `id`s on target elements and apply `aria-controls` and `aria-expanded` when implementing toggle triggers.
