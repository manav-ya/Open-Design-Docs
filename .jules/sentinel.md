# Sentinel Journal

## Security Patterns

### Tabnabbing Prevention in MDN Exports
MDN-exported sites often contain links with `target="_blank"` in both static HTML and escaped within a `#hydration` JSON block. To fully secure the site against tabnabbing, `rel="noopener noreferrer"` must be applied to both contexts. Surgical string replacement is preferred over complex regex to avoid corruption of the minified HTML and JSON structure.
