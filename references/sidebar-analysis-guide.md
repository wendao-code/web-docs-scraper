# 侧边栏分析指南

当分析一个文档网站的侧边栏时，按照以下步骤进行。

## 识别侧边栏的方法

### 1. 关键词匹配

在 snapshot 中搜索以下关键词：

- `Docs sidebar`
- `sidebar`
- `navigation`
- `menu`
- `nav`
- `aside`
- `tree`

### 2. 结构特征

侧边栏通常具有以下特征：

- 包含多级链接（标题 + 子项）
- 有 `aria-label` 或 `role` 属性
- 包含 `ul > li > a` 层级结构
- 有折叠/展开按钮（`expanded`, `collapsed` 属性）

### 3. 常见框架选择器

| 框架 | 侧边栏选择器 | 正文选择器 |
|------|-------------|-----------|
| Docusaurus | `nav[aria-label="Docs sidebar"]` | `main article .theme-doc-markdown` |
| Docusaurus v1 | `.navPusher .wrapper .navGroup` | `.docsWrapper article` |
| VuePress | `.sidebar` | `.theme-default-content` |
| VitePress | `.VPSidebar` | `.VPDoc .content` |
| MkDocs Material | `.md-sidebar--primary` | `article.md-content__inner` |
| Sphinx | `.sphinxsidebar` | `.body, .section` |
| GitBook | `.sidebar-summary` | `.page-inner` |
| Ant Design Docs | `.markdown` | `.markdown` |
| ReadTheDocs | `.wy-menu` | `.section` |
| Hugo | `.sidebar` | `.content` |

## 侧边栏提取 JS 模板

### 模板 A：标准树形结构

适用于 Docusaurus 等有明确层级的侧边栏：

```javascript
(() => {
  const container = document.querySelector('nav[aria-label="Docs sidebar"]');
  if (!container) return JSON.stringify([]);
  
  const extract = (element, depth = 0) => {
    const items = [];
    const children = element.children;
    for (const child of children) {
      const link = child.querySelector(':scope > a');
      const subList = child.querySelector(':scope > ul, :scope > div > ul');
      
      if (link) {
        const href = link.getAttribute('href');
        const text = link.textContent.trim();
        if (text && href) {
          const item = { title: text, url: href, depth };
          if (subList) {
            item.children = extract(subList, depth + 1);
          }
          items.push(item);
        }
      } else if (subList) {
        // 分组标题（无链接）
        const title = child.querySelector('div, p, span');
        const groupTitle = title ? title.textContent.trim() : 'Group';
        items.push({ title: groupTitle, type: 'group', depth, children: extract(subList, depth + 1) });
      }
    }
    return items;
  };
  
  const rootList = container.querySelector(':scope > ul, :scope > div > ul') || container;
  return JSON.stringify(extract(rootList));
})()
```

### 模板 B：扁平链接列表

适用于简单文档站：

```javascript
(() => {
  const container = document.querySelector('.sidebar, nav, aside');
  if (!container) return JSON.stringify([]);
  
  const links = [];
  for (const a of container.querySelectorAll('a')) {
    const href = a.getAttribute('href');
    const text = a.textContent.trim();
    if (text && href) {
      links.push({ title: text, url: href });
    }
  }
  return JSON.stringify(links);
})()
```

## 正文提取 JS 模板

```javascript
(() => {
  // 尝试多个选择器，按优先级
  const selectors = [
    'main article .theme-doc-markdown',     // Docusaurus
    '.theme-default-content',                // VuePress
    '.VPDoc .content',                       // VitePress
    'article.md-content__inner',             // MkDocs
    '.body, .section',                       // Sphinx
    '.page-inner',                           // GitBook
    '.markdown',                             // Ant Design
    'article',                               // Generic
    'main > .content',                       // Generic
    'main',                                  // Fallback
  ];
  
  for (const selector of selectors) {
    const el = document.querySelector(selector);
    if (el) {
      // 移除锚点链接、面包屑等非内容元素
      const clone = el.cloneNode(true);
      for (const nav of clone.querySelectorAll('nav, .anchor, .hash-link')) {
        nav.remove();
      }
      return clone.outerHTML;
    }
  }
  return 'content not found';
})()
```
