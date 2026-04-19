# Troubleshooting Guide

## 网站提供原生 Markdown 导出

许多 API 文档站（如 Apifox、Swagger、Postman 等）提供内置导出功能：

1. 用 playwright-cli 打开页面，查找"复制"、"导出"、"Export"等按钮
2. 点击导出按钮，选择 Markdown 格式
3. 使用 `playwright-cli dialog-accept` 接受下载
4. 下载的文件会自动保存到 `.playwright-cli/` 目录

**示例**：
```bash
npx playwright-cli open <url>
npx playwright-cli snapshot  # 查找导出按钮
npx playwright-cli click <导出按钮ref>
npx playwright-cli click <markdown选项ref>
npx playwright-cli dialog-accept
```

## 导航结构识别问题

- 检查是否同时有侧边栏和顶部导航栏
- 有些网站需要点击展开菜单才能看到完整链接
- 某些框架（如 VitePress）侧边栏是动态加载的，需要等待加载完成

## playwright-cli 无法连接浏览器

- playwright-cli 的 subprocess 调用无法连接到已打开的浏览器会话
- 改用 WebFetch 或 requests 直接 HTTP 请求
- 大多数文档站是 SSR 渲染，可以直接 HTTP 请求获取

## markitdown 表格转换失败

- 复杂表格（合并单元格、嵌套表格）转换效果差
- 转换后检查表格格式，必要时手动修复
- 可以提取表格 HTML 直接保留或转换为简单 Markdown

## index.html 无法加载文档

- 浏览器不允许 `file://` 协议使用 `fetch()`
- 必须启动本地 HTTP 服务器：`python -m http.server 8080 -d <输出目录>`
- 然后访问 `http://localhost:8080/index.html`

## 端口冲突导致显示旧内容

**症状**：预览打开后，侧边栏标题显示的是之前的文档名称（如爬取 Element Plus 但显示 Playwright 文档）

**原因**：8080 端口已被另一个 HTTP 服务器占用（通常是从不同目录启动的旧服务），导致新服务器无法正常绑定端口，或浏览器访问的是旧服务的内容

**解决方案**：
1. 列出所有运行中的 HTTP 服务器，检查端口和目录
2. 停止占用 8080 端口的旧服务（使用 `StopCommand` 或终端停止）
3. 重新启动新服务器，确保 `-d` 参数指向正确的输出目录
4. 如果无法停止旧服务，换用其他端口（如 8081、8082）
5. 使用新端口的 OpenPreview URL 打开预览
6. 验证侧边栏标题是否正确

**预防措施**：在启动新服务前，始终先检查端口占用情况

## README.md 没有二级标题

- 有些文档的 README.md 只有 `# 一级标题` 和列表项，没有 `## 章节标题`
- 查看器模板已自动处理这种情况——当没有二级标题时，自动创建"文档"默认分组

## onclick 引号转义问题

- 文件名包含特殊字符（如 `'`、`"`）时，内联 onclick 会导致 JS 错误
- 查看器模板已使用 `data-file` 属性 + `addEventListener` 避免此问题
