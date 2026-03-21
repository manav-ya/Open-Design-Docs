# Palette UX Journal

Critical UX and accessibility learnings.

## Operational Workflow
1. 🔍 **OBSERVE**: Identify UX opportunities.
2. 🎯 **SELECT**: Choose the best micro-improvement.
3. 🖌️ **PAINT**: Implement accessible code.
4. ✅ **VERIFY**: Test the experience.
5. 🎁 **PRESENT**: Share enhancement via PR.

## 2026-03-21 - [Icon Button Accessibility]
**Learning:** Icon-only buttons without text content are inaccessible to screen reader users unless provided with an explicit label.
**Action:** Always add `aria-label` and `title` to interactive elements that lack visible text, and ensure backdrops have descriptive labels for closing.
