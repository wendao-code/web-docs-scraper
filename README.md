# Web Docs Scraper

一个用于爬取文档网站并转换为离线可读 Markdown 文件的完整工具，自带精美的 HTML 查看器。

A comprehensive skill for scraping documentation websites and converting them into offline-readable Markdown files with a beautiful HTML viewer.

## 功能特性 / Features

- **多框架支持 / Multi-framework Support**: 支持 Docusaurus、VuePress、VitePress、MkDocs、Sphinx、GitBook 以及自定义文档网站
- **自动导航提取 / Automatic Navigation Extraction**: 分析侧边栏结构，提取所有文档链接
- **HTML 转 Markdown / HTML to Markdown Conversion**: 使用 markitdown 进行可靠的内容转换
- **内置 HTML 查看器 / Built-in HTML Viewer**: 精美的离线阅读器，支持侧边栏导航、代码高亮和响应式设计
- **端口冲突管理 / Port Conflict Management**: 自动检测和解决预览时的端口冲突问题

## 目录结构 / Directory Structure

```
web-docs-scraper/
├── SKILL.md                          # 主技能定义文件 / Main skill definition file
├── assets/
│   └── doc-viewer-template.html      # HTML 查看器模板，带侧边栏导航 / HTML viewer template with sidebar navigation
├── references/
│   ├── common-selectors.md           # 主流文档框架的 CSS 选择器 / CSS selectors for popular documentation frameworks
│   ├── sidebar-analysis-guide.md     # 侧边栏导航结构分析指南 / Guide for analyzing sidebar navigation structures
│   ├── troubleshooting.md            # 常见问题和解决方案 / Common issues and solutions
│   └── url-filtering.md              # 不同框架的 URL 过滤规则 / URL filtering rules for different frameworks
└── scripts/
    └── site-config-template.py       # 特定网站爬虫配置模板 / Template for site-specific scraper configurations
```

## 工作原理 / How It Works

本工具遵循系统化的工作流程：

This skill follows a systematic workflow:

1. **环境检查 / Environment Check**: 验证依赖项（requests、beautifulsoup4、markitdown）
2. **结构分析 / Structure Analysis**: 识别导航容器、内容区域和 URL 模式
3. **原生导出检查 / Native Export Check**: 查找内置的 Markdown 导出按钮
4. **导航验证 / Navigation Validation**: 提取并验证所有文档链接
5. **爬取与转换 / Scrape & Convert**: 通过 HTTP 请求获取页面并转换为 Markdown
6. **完整性验证 / Integrity Verification**: 确保所有文档成功爬取
7. **README 生成 / README Generation**: 为 HTML 查看器创建导航索引
8. **HTML 查看器 / HTML Viewer**: 复制查看器模板并启动预览服务器

## 支持的框架 / Supported Frameworks

| 框架 Framework | 内容选择器 Content Selector | 侧边栏选择器 Sidebar Selector |
|---------------|---------------------------|---------------------------|
| Docusaurus | `article .theme-doc-markdown` | `nav[aria-label="Docs sidebar"]` |
| VuePress | `.theme-default-content` | `.sidebar` |
| VitePress | `.VPDoc .content` | `.VPSidebar` |
| MkDocs Material | `article.md-content__inner` | `.md-sidebar--primary` |
| Sphinx | `.body, .section` | `.sphinxsidebar` |
| GitBook | `.page-inner` | `.sidebar-summary` |
| ReadTheDocs | `.section` | `.wy-menu` |

## 输出格式 / Output Format

爬取器会生成一个完整的离线文档查看器：

The scraper generates a complete offline documentation viewer:

```
<网站名>-docs/
├── index.html          # HTML 查看器，带侧边栏导航 / HTML viewer with sidebar navigation
├── README.md           # 导航索引 / Navigation index
├── scrape-<网站名>.py  # 定制爬虫脚本 / Custom scraper script
├── intro.md            # 第一个文档页面 / First document page
└── ...                 # 所有爬取的 Markdown 文档 / All scraped documents in Markdown
```

## 快速开始 / Getting Started

### 安装 / Installation

1. 将本仓库克隆到 Trae IDE 的技能目录
2. 确保安装了必要的 Python 依赖：

```bash
pip install requests beautifulsoup4 markitdown
```

### 使用 / Usage

1. **安装技能 / Install the skill**: 将本仓库克隆到 Trae IDE 的技能目录
2. **提供 URL / Provide a URL**: 向 AI 提供要爬取的文档网站 URL
3. **查看输出 / Review the output**: 在内置 HTML 查看器中浏览爬取结果

## 常见问题 / Common Issues

| 问题 Issue | 解决方案 Solution |
|-----------|------------------|
| 预览显示旧内容 Preview shows old content | 停止现有的 HTTP 服务器或换用其他端口 / Stop existing HTTP servers or use a different port |
| 找不到导航 Navigation not found | 某些网站需要浏览器自动化（playwright-cli）来处理动态内容 / Some sites require browser automation (playwright-cli) for dynamic content |
| 表格转换失败 Table conversion fails | 复杂表格可能需要手动修复 / Complex tables may need manual fix after markitdown conversion |
| 无法加载文档 Cannot load documents | 必须启动 HTTP 服务器，不能用 file:// 协议 / Must start HTTP server, cannot use file:// protocol |

## 使用示例 / Example Usage

```
用户/ User: "爬取 Element Plus 文档，地址 https://element-plus.org/"

AI: [使用 web-docs-scraper 技能提取所有组件文档]
     [Uses web-docs-scraper skill to extract all component docs]

结果/ Result: 包含 10+ 组件页面的离线查看器，可随时浏览
             Offline viewer with 10+ component pages, ready for browsing
```

## 许可证 / License

MIT

## 贡献 / Contributing

欢迎提交 Issue 和 Pull Request！

Feel free to submit Issues and Pull Requests!
