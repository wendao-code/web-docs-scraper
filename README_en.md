# Web Docs Scraper

A comprehensive skill for scraping documentation websites and converting them into offline-readable Markdown files with a beautiful HTML viewer.

> 📖 中文版请查看 [README.md](README.md)

## Features

- **Multi-framework Support**: Works with Docusaurus, VuePress, VitePress, MkDocs, Sphinx, GitBook, and custom documentation sites
- **Automatic Navigation Extraction**: Analyzes sidebar structure to extract all document links
- **HTML to Markdown Conversion**: Uses markitdown for reliable content conversion
- **Built-in HTML Viewer**: Beautiful offline reader with sidebar navigation, code highlighting, and responsive design
- **Port Conflict Management**: Automatic detection and resolution of port conflicts during preview

## Directory Structure

```
web-docs-scraper/
├── SKILL.md                          # Main skill definition file
├── assets/
│   └── doc-viewer-template.html      # HTML viewer template with sidebar navigation
├── references/
│   ├── common-selectors.md           # CSS selectors for popular documentation frameworks
│   ├── sidebar-analysis-guide.md     # Guide for analyzing sidebar navigation structures
│   ├── troubleshooting.md            # Common issues and solutions
│   └── url-filtering.md              # URL filtering rules for different frameworks
└── scripts/
    └── site-config-template.py       # Template for site-specific scraper configurations
```

## How It Works

This skill follows a systematic workflow:

1. **Environment Check**: Verifies dependencies (requests, beautifulsoup4, markitdown)
2. **Structure Analysis**: Identifies navigation containers, content areas, and URL patterns
3. **Native Export Check**: Looks for built-in Markdown export buttons
4. **Navigation Validation**: Extracts and verifies all document links
5. **Scrape & Convert**: Fetches pages via HTTP requests and converts to Markdown
6. **Integrity Verification**: Ensures all documents were successfully scraped
7. **README Generation**: Creates navigation index for the HTML viewer
8. **HTML Viewer**: Copies viewer template and starts preview server

## Supported Frameworks

| Framework | Content Selector | Sidebar Selector |
|-----------|-----------------|------------------|
| Docusaurus | `article .theme-doc-markdown` | `nav[aria-label="Docs sidebar"]` |
| VuePress | `.theme-default-content` | `.sidebar` |
| VitePress | `.VPDoc .content` | `.VPSidebar` |
| MkDocs Material | `article.md-content__inner` | `.md-sidebar--primary` |
| Sphinx | `.body, .section` | `.sphinxsidebar` |
| GitBook | `.page-inner` | `.sidebar-summary` |
| ReadTheDocs | `.section` | `.wy-menu` |

## Output Format

The scraper generates a complete offline documentation viewer:

```
<site-name>-docs/
├── index.html          # HTML viewer with sidebar navigation
├── README.md           # Navigation index
├── scrape-<site>.py    # Custom scraper script
├── intro.md            # First document page
└── ...                 # All scraped documents in Markdown
```

## Getting Started

### Installation

1. Clone this repository into your Trae IDE skills directory
2. Ensure the required Python dependencies are installed:

```bash
pip install requests beautifulsoup4 markitdown
```

### Usage

1. **Install the skill**: Clone this repository into your Trae IDE skills directory
2. **Provide a URL**: Give the AI the URL of the documentation site you want to scrape
3. **Review the output**: Browse the scraped results in the built-in HTML viewer

## Common Issues

| Issue | Solution |
|-------|----------|
| Preview shows old content | Stop existing HTTP servers or use a different port |
| Navigation not found | Some sites require browser automation (playwright-cli) for dynamic content |
| Table conversion fails | Complex tables may need manual fix after markitdown conversion |
| Cannot load documents | Must start HTTP server, cannot use file:// protocol |

## Example Usage

```
User: "Scrape the Element Plus documentation at https://element-plus.org/"

AI: [Uses web-docs-scraper skill to extract all component docs]

Result: Offline viewer with 10+ component pages, ready for browsing
```

## License

MIT

## Contributing

Feel free to submit Issues and Pull Requests!
