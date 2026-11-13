# 收录来源与规则

核查日期：2026 年 11 月 13 日。来源配置见 [sources.yaml](../config/sources.yaml)。

## 来源

| 公司 | 站点或栏目 | 文章入口 |
|---|---|---|
| OpenAI | OpenAI | 站点地图、News RSS、News 列表 |
| OpenAI | OpenAI Developers | 站点地图、Blog 列表 |
| Anthropic | Anthropic | 站点地图、News、Research、Engineering、Institute 列表 |
| Anthropic | Claude | 站点地图、resources/articles 列表 |
| Anthropic | Claude Developers | 站点地图、claude.dev 首页文章列表 |
| Anthropic | Alignment Science | 首页历史文章列表 |
| Anthropic | Transformer Circuits | 首页历史列表、Atom feed.xml |

## 收录范围

收录英文或默认语言的官方文章，包括新闻、研究、工程、产品发布、应用指南和客户案例。翻译镜像、视频和普通产品页不单独收录。

## 链接与日期

- `claude.com/blog` 已迁移至 `claude.com/resources/articles`；旧链接按页面的规范链接合并。
- OpenAI 的客户案例、工作指南、Academy 和嵌套 `/index/` 路径均纳入收录。
- Anthropic 的 `/news/product` 等分类页用于发现文章，不作为文章归档。
- Transformer Circuits 的 Atom `updated` 字段保存为更新时间。
- 发布日期取官方 RSS 或正文元数据、标题附近的日期。页面底部相关阅读的日期不作为当前文章的发布日期。
- 研究摘要页和论文链接页分别标记为 `short_page`、`reference_page`，并保留论文链接。

## 维护记录

来源检查结果保存在 `state/sources.json`，待重试条目保存在 `state/pending.jsonl`。正文获取成功后才计入归档数量。
