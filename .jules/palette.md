## 2026-03-14 - [Maintaining existing accessibility elements]
**Learning:** Even when adding modern accessibility attributes like `aria-label` and `title`, existing elements like `<span class="visually-hidden">` should be preserved if they are already present, to avoid regressions and ensure maximum compatibility with various screen readers.
**Action:** When improving accessibility, only add missing attributes and do not remove existing redundant-looking elements unless they are confirmed to cause issues.
