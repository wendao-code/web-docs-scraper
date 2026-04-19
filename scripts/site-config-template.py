"""
网站: Playwright Python Documentation
基础URL: https://playwright.dev/python
框架: Docusaurus
生成日期: 2026-04-18
"""

import subprocess
import json
import os
import time
from urllib.parse import urljoin

SITE_NAME = "playwright-python-docs"
BASE_URL = "https://playwright.dev/python"
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")

# --- 侧边栏提取 JS ---
# 使用 Docusaurus 的 Docs sidebar 导航容器
SIDEBAR_JS = """
(() => {
  const container = document.querySelector('nav[aria-label="Docs sidebar"]');
  if (!container) return JSON.stringify({ error: 'sidebar not found' });

  const extractItems = (element) => {
    const items = [];
    const children = element.children;
    for (const child of children) {
      const tag = child.tagName ? child.tagName.toLowerCase() : '';
      if (tag === 'list') {
        items.push(...extractItems(child));
        continue;
      }
      if (tag !== 'listitem') continue;

      // Try to find a direct link in this listitem
      const link = child.querySelector(':scope > link');
      const button = child.querySelector(':scope > button');
      const subList = child.querySelector(':scope > list');

      if (button) {
        // Collapsible group (e.g. "Getting Started", "Guides")
        const groupTitle = button.textContent.trim().replace(' [expanded]', '').replace(' [collapsed]', '');
        const group = { type: 'group', title: groupTitle, children: [] };
        if (subList) {
          group.children = extractItems(subList);
        }
        items.push(group);
      } else if (link) {
        const href = link.getAttribute('/url') || link.getAttribute('href');
        const text = link.textContent.trim();
        if (text && href) {
          items.push({ type: 'link', title: text, url: href });
        }
        // If also has sublist under a link
        if (subList) {
          const lastItem = items[items.length - 1];
          if (lastItem) {
            lastItem.children = extractItems(subList);
          }
        }
      } else if (subList) {
        items.push(...extractItems(subList));
      }
    }
    return items;
  };

  const rootList = container.querySelector(':scope > list');
  const result = rootList ? extractItems(rootList) : extractItems(container);
  return JSON.stringify(result);
})()
"""

# --- 正文提取 JS ---
CONTENT_JS = """
(() => {
  const selectors = [
    'main article .theme-doc-markdown',
    '.theme-doc-markdown',
    'article',
    'main',
  ];
  for (const selector of selectors) {
    const el = document.querySelector(selector);
    if (el) {
      const clone = el.cloneNode(true);
      // Remove nav, breadcrumbs, and next/prev navigation
      for (const nav of clone.querySelectorAll('nav, .anchor, .hash-link')) {
        nav.remove();
      }
      return clone.outerHTML;
    }
  }
  return 'content not found';
})()
"""


def is_doc_url(url):
    """判断是否为文档内部链接"""
    if not url:
        return False
    # 排除锚链接和外部链接
    if url.startswith('#') or url.startswith('http'):
        return False
    # 只取 /python/docs/ 开头的文档链接
    return '/python/docs/' in url


def extract_sidebar():
    """提取侧边栏菜单（需要浏览器已打开页面）"""
    result = subprocess.run(
        ['npx', 'playwright-cli', 'eval', SIDEBAR_JS],
        capture_output=True, text=True, shell=True,
        encoding='utf-16-le', errors='replace'
    )
    output = result.stdout
    # Parse output
    if '### Result' in output:
        raw = output.split('### Result')[1].split('###')[0].strip()
        if raw.startswith('"') and raw.endswith('"'):
            raw = raw[1:-1]
        raw = raw.replace('\\"', '"').replace('\\\\', '\\')
        return json.loads(raw)
    return []


def collect_doc_links(sidebar_items):
    """递归收集所有文档链接"""
    links = []
    for item in sidebar_items:
        if item.get('type') == 'link' and is_doc_url(item.get('url', '')):
            links.append(item)
        if item.get('children'):
            links.extend(collect_doc_links(item['children']))
    return links


def crawl_page(url, output_file):
    """爬取单个页面并保存正文 HTML"""
    # Navigate to page
    subprocess.run(
        ['npx', 'playwright-cli', 'goto', url],
        capture_output=True, shell=True
    )
    time.sleep(1)  # brief wait for render

    # Extract content
    result = subprocess.run(
        ['npx', 'playwright-cli', 'eval', CONTENT_JS],
        capture_output=True, text=True, shell=True,
        encoding='utf-16-le', errors='replace'
    )
    output = result.stdout
    if '### Result' in output:
        raw = output.split('### Result')[1].split('###')[0].strip()
        if raw.startswith('"') and raw.endswith('"'):
            raw = raw[1:-1]
        raw = raw.replace('\\"', '"').replace('\\\\', '\\')
        raw = raw.replace('\\n', '\n').replace('\\t', '\t')
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(raw)
        return True
    return False


def convert_to_md(html_file, md_file):
    """使用 markitdown 转换 HTML 为 Markdown"""
    try:
        from markitdown import MarkItDown
        md_converter = MarkItDown()
        result = md_converter.convert(html_file)
        text = result.text_content.strip()
        # Clean up surrounding quotes
        if text.startswith('"\\n'):
            text = text[3:]
        if text.startswith('"'):
            text = text[1:]
        if text.endswith('\\n"') or text.endswith('\n"'):
            text = text[:-2]
        if text.endswith('"'):
            text = text[:-1]
        with open(md_file, 'w', encoding='utf-8') as f:
            f.write(text + '\n')
        return True
    except Exception as e:
        print(f"  Error converting {html_file}: {e}")
        return False


def url_to_filename(url):
    """将 URL 转为文件名"""
    # /python/docs/writing-tests -> writing-tests.md
    path = url.replace('/python/docs/', '').rstrip('/')
    if not path or path == 'intro':
        path = 'intro'
    return path


def run():
    """主入口"""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Output directory: {OUTPUT_DIR}")

    # Step 1: Extract sidebar
    print("Extracting sidebar menu...")
    sidebar = extract_sidebar()
    if not sidebar or (isinstance(sidebar, dict) and 'error' in sidebar):
        print("ERROR: Failed to extract sidebar. Make sure the browser is open on the docs page.")
        return

    doc_links = collect_doc_links(sidebar)
    print(f"Found {len(doc_links)} document pages to scrape.")

    # Step 2: Crawl each page
    html_dir = os.path.join(OUTPUT_DIR, "_html")
    os.makedirs(html_dir, exist_ok=True)

    print("Crawling pages...")
    for i, link in enumerate(doc_links):
        url = link['url']
        full_url = urljoin(BASE_URL, url) if not url.startswith('http') else url
        filename = url_to_filename(url)
        html_file = os.path.join(html_dir, f"{filename}.html")
        md_file = os.path.join(OUTPUT_DIR, f"{filename}.md")

        print(f"  [{i+1}/{len(doc_links)}] {link['title']} -> {filename}.md")

        # Skip if already exists
        if os.path.exists(md_file):
            print(f"    (already exists, skipping)")
            continue

        success = crawl_page(full_url, html_file)
        if not success:
            print(f"    ERROR: Failed to crawl {full_url}")
            continue

        # Convert to markdown
        convert_success = convert_to_md(html_file, md_file)
        if not convert_success:
            print(f"    ERROR: Failed to convert {html_file}")
            continue

        # Clean up HTML
        if os.path.exists(html_file):
            os.remove(html_file)

        print(f"    OK")

    # Step 3: Generate README.md
    print("Generating README.md navigation index...")
    generate_readme(sidebar, doc_links)

    print(f"\nDone! All documents saved to: {OUTPUT_DIR}")


def generate_readme(sidebar, doc_links):
    """生成 README.md 带导航结构"""
    lines = [f"# {SITE_NAME}\n"]

    def write_items(items_list, indent=0):
        for item in items_list:
            prefix = "  " * indent
            if item.get('type') == 'group':
                level = "##" if indent == 0 else "###"
                lines.append(f"\n{prefix}{level} {item['title']}\n")
                if item.get('children'):
                    write_items(item['children'], indent + 1)
            elif item.get('type') == 'link':
                url = item.get('url', '')
                if is_doc_url(url):
                    filename = url_to_filename(url) + '.md'
                    lines.append(f"{prefix}- [{item['title']}]({filename})")

    write_items(sidebar)

    readme_path = os.path.join(OUTPUT_DIR, "README.md")
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == "__main__":
    run()
