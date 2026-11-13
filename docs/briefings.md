# 与现有每日精选衔接

仓库：`zongtingwei/OpenAI-Anthropic-blog-archive`，默认分支 `main`。使用已连接的 GitHub 工具读取私有仓库；未经认证的 raw URL 无法可靠读取。

| 每日任务 | publisher | 输入 | 已推送账本 |
|---|---|---|---|
| OpenAI博客每日推送 | openai | indexes/briefing-openai.json | state/deliveries/openai.json |
| Claude 博客每日推送 | anthropic | indexes/briefing-anthropic.json | state/deliveries/anthropic.json |

1. 读取 `reports/latest-run.json` 和 `state/sources.json`。说明数据截止时间；超过 36 小时未成功完成流程、来源发现错误或当天正文抓取失败时说明具体缺口，必要时实时访问官方入口补充。
2. 读取对应 briefing 文件和最新账本。候选文件是最近一次构建的快照，仍需用最新账本过滤。同一文章、同一 `content_hash` 不重复推荐；有实质修订可标注“更新”后重推。
3. 优先最近 24 小时新发布/实质修订，兼顾三专题；不足十篇扩大到 7 天、30 天，再用未推送的历史精选。`first_seen_at` 不是发布时间。不可把首次回填的旧文当作当天新文。
4. 读取每篇的 `<path>/original.md` 后写摘要。产品可用性、访问范围等易变事实需联网核实。每篇说明内容、价值和限制。生命科学区分预测、湿实验、临床证据与企业案例；不从博客宣传推断疗效。
5. 为本次选中的文章保存 `<path>/summary.zh.md`，头部格式见下。若有余量，可从 `state/enrichment.jsonl` 补充最多 10 篇重点领域历史摘要；不增加用户收到的精选数量。
6. 将本期中文精选保存到 `digests/curated/<publisher>/YYYY-MM-DD.md`，并在对应账本追加每篇的 `article_id`、`url`、`content_hash`、`delivered_at`、`thread_id`。同日再次运行用时间后缀避免覆盖已发送的另一期。
7. 使用 GitHub Git Tree/Commit API 一次提交摘要、日报和账本，读取最新 main 的 head 并以它为父提交；普通快进更新，不强推。遇到并发 head 变化时重新读取并合并账本后再试，不能覆盖另一任务或 Actions 的更新。仅在内容准备好并成功保存后发布本期推送；若保存失败，明确说明，保留聊天中的推送记录作为下次去重后备。

```yaml
---
article_id: "稳定 ID"
source_content_hash: "本次所读正文 SHA-256"
generated_at: "ISO 8601 时间"
language: zh-CN
method: codex_reading
---
```

随后用中文写标题、2–3 句摘要、应用价值、证据限制与原文链接。未知数据直接说明，不能编造作者、发布日期或实验结果。

任务时刻保持北京时间每天 09:00，保留各自原有聊天与通知设置。归档由 GitHub Actions 执行，与 Codex 桌面端是否在线无关；精选推送仍由现有 Codex 调度机制负责。
