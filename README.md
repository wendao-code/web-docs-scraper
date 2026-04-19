# Web Docs Scraper

一个用于爬取文档网站并转换为离线可读 Markdown 文件的完整工具，自带精美的 HTML 查看器。

> 📖 English version available at [README_en.md](README_en.md)

## 功能特性

- **多框架支持**: 支持 Docusaurus、VuePress、VitePress、MkDocs、Sphinx、GitBook 以及自定义文档网站
- **自动导航提取**: 分析侧边栏结构，提取所有文档链接
- **HTML 转 Markdown**: 使用 markitdown 进行可靠的内容转换
- **内置 HTML 查看器**: 精美的离线阅读器，支持侧边栏导航、代码高亮和响应式设计
- **端口冲突管理**: 自动检测和解决预览时的端口冲突问题

## 目录结构

```
web-docs-scraper/
├── SKILL.md                          # 主技能定义文件
├── assets/
│   └── doc-viewer-template.html      # HTML 查看器模板，带侧边栏导航
├── references/
│   ├── common-selectors.md           # 主流文档框架的 CSS 选择器
│   ├── sidebar-analysis-guide.md     # 侧边栏导航结构分析指南
│   ├── troubleshooting.md            # 常见问题和解决方案
│   └── url-filtering.md              # 不同框架的 URL 过滤规则
└── scripts/
    └── site-config-template.py       # 特定网站爬虫配置模板
```

## 工作原理

本工具遵循系统化的工作流程：

1. **环境检查**: 验证依赖项（requests、beautifulsoup4、markitdown）
2. **结构分析**: 识别导航容器、内容区域和 URL 模式
3. **原生导出检查**: 查找内置的 Markdown 导出按钮
4. **导航验证**: 提取并验证所有文档链接
5. **爬取与转换**: 通过 HTTP 请求获取页面并转换为 Markdown
6. **完整性验证**: 确保所有文档成功爬取
7. **README 生成**: 为 HTML 查看器创建导航索引
8. **HTML 查看器**: 复制查看器模板并启动预览服务器

## 支持的框架

| 框架 | 内容选择器 | 侧边栏选择器 |
|------|-----------|-------------|
| Docusaurus | `article .theme-doc-markdown` | `nav[aria-label="Docs sidebar"]` |
| VuePress | `.theme-default-content` | `.sidebar` |
| VitePress | `.VPDoc .content` | `.VPSidebar` |
| MkDocs Material | `article.md-content__inner` | `.md-sidebar--primary` |
| Sphinx | `.body, .section` | `.sphinxsidebar` |
| GitBook | `.page-inner` | `.sidebar-summary` |
| ReadTheDocs | `.section` | `.wy-menu` |

## 输出格式

爬取器会生成一个完整的离线文档查看器：

```
<网站名>-docs/
├── index.html          # HTML 查看器，带侧边栏导航
├── README.md           # 导航索引
├── scrape-<网站名>.py  # 定制爬虫脚本
├── intro.md            # 第一个文档页面
└── ...                 # 所有爬取的 Markdown 文档
```

## 快速开始

### 安装

1. 将本仓库克隆到 Trae IDE 的技能目录
2. 确保安装了必要的 Python 依赖：

```bash
pip install requests beautifulsoup4 markitdown
```

### 使用

1. **安装技能**: 将本仓库克隆到 Trae IDE 的技能目录
2. **提供 URL**: 向 AI 提供要爬取的文档网站 URL
3. **查看输出**: 在内置 HTML 查看器中浏览爬取结果

## 常见问题

| 问题 | 解决方案 |
|------|---------|
| 预览显示旧内容 | 停止现有的 HTTP 服务器或换用其他端口 |
| 找不到导航 | 某些网站需要浏览器自动化（playwright-cli）来处理动态内容 |
| 表格转换失败 | 复杂表格可能需要手动修复 |
| 无法加载文档 | 必须启动 HTTP 服务器，不能用 file:// 协议 |

## 使用示例

```
用户: "爬取 Element Plus 文档，地址 https://element-plus.org/"

AI: [使用 web-docs-scraper 技能提取所有组件文档]

结果: 包含 10+ 组件页面的离线查看器，可随时浏览
```

## 许可证

MIT

## 贡献

欢迎提交 Issue 和 Pull Request！
