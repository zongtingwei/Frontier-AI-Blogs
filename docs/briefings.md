# 每日推送

OpenAI 和 Anthropic 分别生成一份中文日报，优先收录大模型、办公生产力和生命科学文章。

## 数据文件

| 公司 | 候选文章 | 推送记录 |
|---|---|---|
| OpenAI | `indexes/briefing-openai.json` | `state/deliveries/openai.json` |
| Anthropic | `indexes/briefing-anthropic.json` | `state/deliveries/anthropic.json` |

## 选文与撰写

1. 检查 `reports/latest-run.json` 和 `state/sources.json`，确定数据截止时间。超过 36 小时未成功更新或来源有缺口时，访问官方页面补充；抓取报错留在维护记录中。
2. 用最新推送记录过滤候选文章。同一文章、同一 `content_hash` 只推送一次；正文有实质修订时标注“更新”。
3. 优先选择最近 24 小时发布或修订的文章。不足十篇时依次扩大到 7 天、30 天，再补充未推送的历史文章，并标注“往期文章”。发布日期取 `published_at`，首次收录时间取 `first_seen_at`。
4. 阅读每篇 `original.md` 后撰写标题、2–3 句摘要、具体用途和证据限制。涉及当前产品可用性时核实官网；区分模型预测、湿实验、临床结果和企业自报数据。
5. 使用简短标题和具体陈述，直接说明做了什么、得到什么结果、有哪些限制。省去口号、“值得关注”等推荐套话，以及“与你的研究相关”等个人化措辞。保留事实所需的数据、出处和不确定性。

## 保存与去重

每篇摘要保存到 `<path>/summary.zh.md`，文件头格式如下：

```yaml
---
article_id: "文章 ID"
source_content_hash: "原文 SHA-256"
generated_at: "ISO 8601 时间"
language: zh-CN
method: codex_reading
---
```

日报保存到 `digests/curated/<publisher>/YYYY-MM-DD.md`。在对应推送记录中追加 `article_id`、`url`、`content_hash`、`delivered_at`、`thread_id`。同日多期使用时间后缀。

摘要、日报和推送记录在同一次提交中保存，成功后发送日报。提交以最新 `main` 为父提交；发生并发更新时，重新读取并合并推送记录，再快进提交。保存失败时报告发送状态，保留聊天记录供下次去重。

历史摘要从 `state/enrichment.jsonl` 补充，每次最多 10 篇，不计入当期日报篇数。

## 时间安排

GitHub Actions 负责归档更新。现有两条每日推送任务按北京时间每天 09:00 运行。
