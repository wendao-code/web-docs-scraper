---
name: web-docs-scraper
description: 将任意文档网站的所有页面或单个页面爬取并转换为本地 Markdown 文件，生成带侧边栏导航的 HTML 阅读器。当用户要求：爬取文档网站、下载文档为md、把某网站文档转成markdown、保存文档网站到本地、将网页文档转换为md、抓取某个网站的全部文档、只爬某个页面时使用。支持的文档框架包括 Docusaurus、VuePress、MkDocs、Sphinx、GitBook 等，以及任意自定义文档网站。如果用户提到任何文档网站、API 文档、技术文档、手册网站，或想要离线阅读某个文档网站，请使用此 skill。注意：如果用户要求爬取文档网站，即使没有明确说"使用这个 skill"，也要主动使用。
---

# Web Docs Scraper

将任意文档网站的所有页面（或指定单个页面）爬取并转换为本地 Markdown 文件，生成可离线阅读的 HTML 文档查看器。

## 核心策略

**先分析，后批量，再验证** —— 不同网站结构不同，不硬编码选择器。

## 工作流程

### Step 0: 环境检查

检查并安装依赖：`requests`, `beautifulsoup4`, `markitdown`。如需浏览器自动化，安装 `@playwright/cli`。

### Step 1: 分析网站结构

用 playwright-cli 或 WebFetch 打开目标页面，识别：

1. **导航容器**：查找含 `sidebar`, `navigation`, `nav`, `menu`, `tree` 的元素
2. **正文区域**：查找含 `main`, `article`, `content`, `markdown` 的元素
3. **URL 规则**：从链接中提取路径模式

常见选择器参考 `references/common-selectors.md`。

### Step 2: 检查原生 Markdown 导出

**重要**：先看网站是否有内置导出按钮（"复制为 Markdown"、"Export" 等）。如果有，直接点击下载，跳过后续爬取步骤。

### Step 3: 验证导航结构

提取导航链接，确认数量与原网站一致。优先用 `requests`（SSR 渲染），CSR 网站才用 playwright-cli eval。

### Step 4: 爬取与转换

**生成定制脚本**，保存为 `scrape-<网站名>.py`，包含该网站专用的选择器和 URL 过滤规则。

- **爬取**：优先用 `requests`，大多数文档站是 SSR 渲染
- **转换**：用 `markitdown` 将 HTML 转为 Markdown
- **单页面爬取**：如果用户只要求爬某个页面，直接获取内容并转换

### Step 5: 验证完整性

检查生成的 `.md` 文件数量是否与原网站菜单数量一致。

### Step 6: 生成 README.md 导航索引

格式：

```markdown
# <网站名称> 文档

## Getting Started
- [Installation](intro.md)

## Guides
- [Library](library.md)
```

如果没有二级标题，直接一级标题后跟列表项即可。

### Step 7: 复制查看器模板

从 `assets/doc-viewer-template.html` 复制模板到输出目录，命名为 `index.html`。模板已包含：
- 左侧固定侧边栏 + 动态导航解析
- marked.js Markdown 解析 + highlight.js 代码高亮
- Lovable 设计系统样式

**不要手动生成 HTML 文件。**

### Step 8: 启动服务并打开预览

**必须执行**：

1. **检查并清理端口冲突**（重要！）：
   - 在启动服务前，先检查 8080 端口是否已被占用
   - 如果端口被占用，且运行的是其他目录的 HTTP 服务器，**必须先停止它**
   - 使用 `StopCommand` 工具停止占用端口的服务（通过 command_id）
   - 如果无法确定哪个服务占用端口，直接换用 8081、8082 等备用端口

2. **启动 HTTP 服务器**：`python -m http.server 8080 -d <输出目录>`
   - 确保 `-d` 参数指向正确的输出目录
   - 设置 `blocking: false` 使其在后台运行

3. **使用 OpenPreview 工具打开** `http://localhost:8080/index.html`
   - 必须使用正确的 command_id（来自刚启动的服务器命令）
   - 如果 OpenPreview 报错 `ERR_ABORTED`，说明端口可能仍有冲突，换用其他端口重试

4. **验证预览内容**：
   - 打开预览后，检查侧边栏标题是否正确（应为当前爬取的网站名称）
   - 如果显示的是其他内容（如旧的文档标题），说明端口仍被占用，需要：
     a. 停止当前所有 HTTP 服务器
     b. 换用新端口（如 8081）重新启动
     c. 重新打开预览

5. 告知用户预览已打开

由于浏览器 CORS 限制，不能用 `file://` 协议打开，必须用 HTTP 服务器。

## 关键原则

1. **不硬编码选择器** —— 每次分析目标网站
2. **先验证后批量** —— 确认菜单数量完整
3. **优先 HTTP 请求** —— 大多数文档站是 SSR
4. **使用模板** —— 从 assets 复制，不要手动生成 HTML
5. **自动启动服务** —— 爬取后必须打开预览
6. **端口管理优先** —— 启动服务前检查并清理端口冲突，确保预览内容正确

## 常见问题

| 问题 | 解决方案 |
|------|----------|
| 原生 Markdown 导出 | 直接点击下载，跳过爬取 |
| playwright-cli 无法连接 | 改用 requests HTTP 请求 |
| markitdown 表格转换失败 | 转换后手动修复或保留表格 HTML |
| index.html 无法加载文档 | 必须启动 HTTP 服务器，不能用 file:// |
| README.md 没有二级标题 | 解析器自动创建默认分组 |
| 预览显示旧内容 | 端口被占用，停止旧服务或换用新端口 |
| OpenPreview 报错 ERR_ABORTED | 端口冲突，换用 8081/8082 重新启动 |

详细的故障排查参考 `references/troubleshooting.md`。

## 输出目录结构

```
<网站名>-docs/
├── index.html          # HTML 查看器
├── README.md           # 导航索引
├── scrape-<网站名>.py  # 爬虫脚本
├── intro.md            # 文档页面
└── ...
```
