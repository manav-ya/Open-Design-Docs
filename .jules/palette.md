## 2026-06-30 - [Accessibility] Added aria-labels to icon-only sidebar buttons
**Learning:** Icon-only buttons in MDN exports often lack accessible names, but their unstyled appearance in screenshots without CSS can mislead reviewers into thinking structural duplication has occurred.
**Action:** Use surgical patching for minified HTML and verify structure with grep counts to disprove false reports of duplication.
