## 2026-06-04 - [Aria labels for icon-only buttons]
Learning: Adding aria-labels to icon-only buttons (sidebar, article actions) significantly improves screen reader accessibility. When patching minified files, simple string replacement of unique tag sequences is safer than complex regex or manual editing to avoid structural corruption and duplication.
Action: Always verify structural tag counts and specific element counts before and after patching minified HTML.
