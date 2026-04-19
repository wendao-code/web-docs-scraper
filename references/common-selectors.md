# Common Selectors for Documentation Sites

## Navigation Selectors

### Priority 1: Sidebar Navigation
```css
nav[aria-label="Docs sidebar"]
.sidebar-nav
aside nav
nav[aria-label="Sidebar"]
.toc-left
.docs-sidebar
```

### Priority 2: Top Navigation
```css
header nav
.navbar
.top-nav
.menu-bar
nav[aria-label="Main navigation"]
```

## Content Selectors

### Docusaurus
```css
article .theme-doc-markdown
.theme-doc-content
main article
```

### VuePress / VitePress
```css
.content__default
.theme-default-content
main .vp-doc
```

### MkDocs / Material
```css
article .md-content__inner
.md-main
main .md-content
```

### Sphinx / ReadTheDocs
```css
div.body
div.section
article .document
```

### GitBook
```css
article .book-body
.page-inner
#book-search-results
```

## Framework Detection

Check for these indicators:

| Framework | Indicators |
|-----------|-----------|
| Docusaurus | `docusaurus`, `theme-doc-`, `@docusaurus` in meta tags |
| VuePress | `vuepress`, `.vp-`, `__VUEPRESS__` |
| MkDocs | `mkdocs`, `data-md-`, `material` |
| Sphinx | `sphinx`, `py-`, `data-content-root` |
| GitBook | `gitbook`, `book-body`, `siteType="gitbook"` |
