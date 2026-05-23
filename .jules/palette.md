## 2026-05-13 - Verifying A11Y in No-Build Environments
**Learning:** In repositories containing minified production exports without local static assets (like CSS/JS), Playwright screenshots will appear unstyled. Visual regression cannot be judged by aesthetics alone.
**Action:** Supplement visual verification with explicit DOM attribute assertions and structural integrity checks (e.g., counting header/nav/h1 tags) to ensure the file was not corrupted during surgical patching.
