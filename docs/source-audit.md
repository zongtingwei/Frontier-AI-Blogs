# 初始来源核查（2026-11-13）

七个官方来源的入口在首次运行时均能访问。清单使用配置文件维护，来源错误和数量记录在 `state/sources.json`。

| 来源 | 发现方法 |
|---|---|
| OpenAI | robots 声明的 sitemap 索引及其子地图、官方 News RSS、News 列表 |
| OpenAI Developers | sitemap-index.xml 及子地图、Blog 列表 |
| Anthropic | sitemap.xml；News、Research、Engineering、Institute 列表 |
| Claude | sitemap.xml；resources/articles 列表 |
| Claude Developers | sitemap.xml；claude.dev 首页文章列表 |
| Alignment Science | 首页历史文章列表 |
| Transformer Circuits | 首页历史列表、官方 Atom feed.xml |

核查发现：

- `claude.com/blog` 迁移到了 `claude.com/resources/articles`。同时发现部分旧客户案例路径会跳转，按页面声明的规范链接合并。
- OpenAI RSS 中有客户案例、工作指南、Academy 和嵌套 `/index/` 路径；仅匹配 `/index/<slug>` 会漏掉这些条目，已扩展规则。
- Anthropic 的 `/news/product` 等是分类页，不是独立文章，放入排除记录。
- Transformer Circuits Atom Feed 使用 `updated` 字段。归档将其保存为 `feed_updated_at`，不会擅自将它解释为首次发布日期。
- OpenAI 页面底部的相关阅读含有其他文章的 `<time>` 日期。归档优先采用官方 RSS 的发布日期，或正文标题前的可见日期，不使用全页第一个 `<time>`。已用 2015 年创站文章进行回归验证。
- 部分 Anthropic 主站研究条目是研究摘要或论文链接页，不是关联论文全文。记录为 `short_page` 或 `reference_page`，并保留研究站和论文链接。
- 部分页面返回 HTTP 403 或只有无法完整提取的交互内容。这些记录不会被当作全文成功；原始链接、失败原因和重试状态保留在仓库中。

范围限制：初版优先英文/默认语言，不重复收录翻译镜像；没有声称已找回被删除、未被任何入口索引或受限的历史内容。列表首页与站点地图交叉发现，但尚不保证每个“加载更多”接口都被独立遍历。新增来源和旧站迁移需继续核对。
