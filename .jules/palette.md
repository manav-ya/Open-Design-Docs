## 2026-04-16 - Immediate Accessibility for Hydrated Components
**Learning:** In static HTML exports where components are hydrated by JavaScript, icon-only buttons may lack labels until hydration occurs. Adding explicit `aria-label` attributes directly to the HTML ensures immediate accessibility.
**Action:** Identify critical interactive elements like sidebars and backdrops and provide descriptive `aria-label` attributes in the static source to support users before and after hydration.
