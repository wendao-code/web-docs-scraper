# URL 过滤规则参考

## 判断链接是否为文档链接

### 通用规则

一个链接是文档链接，如果：

1. 相对路径且以 `/docs/` 开头
2. 相对路径且包含文档相关关键词（`guide`, `api`, `reference`, `tutorial`）
3. 与当前页面 URL 在同一域名和路径前缀下
4. 不是锚链接（不以 `#` 开头）
5. 不是外部链接（不以 `http://` 或 `https://` 开头）

### 排除规则

以下链接应排除：

- 锚链接：`#introduction`, `#whats-next`
- 外部链接：GitHub, Discord, Twitter 等
- 导航链接：首页、搜索、切换语言
- 上一页/下一页链接
- 编辑此页链接

### Python 过滤函数示例

```python
from urllib.parse import urlparse

def is_doc_url(url, base_domain):
    """判断是否为文档内部链接"""
    if not url:
        return False
    
    # 排除锚链接
    if url.startswith('#'):
        return False
    
    # 排除外部链接
    if url.startswith('http://') or url.startswith('https://'):
        parsed = urlparse(url)
        if parsed.netloc != base_domain:
            return False
    
    # 排除非文档路径
    exclude_prefixes = ['/api/', '/blog/', '/community/', '/showcase/']
    for prefix in exclude_prefixes:
        if url.startswith(prefix):
            return False
    
    return True
```
