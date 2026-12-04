---
article_id: 83aa29ad46607306ded2
source_content_hash: 3735b172378b3c573ecdd7271317fe1e33f294fca0660354ee22ce4f919a69ee
generated_at: '2026-12-04T12:16:33+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 3735b172378b3c573ecd
source_anchor: performs at the level of Claude Fable 5.1 on most work and costs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:33+00:00'
  source_content_hash: 3735b172378b3c573ecdd7271317fe1e33f294fca0660354ee22ce4f919a69ee
  reading_scope: full_text
---

# Claude Opus 5.5 发布

博客介绍，Claude Opus 5.5 是 Claude 5.5 系列首个模型，多数工作表现达到 Claude Fable 5.1 水平，典型工作负载运行成本比 Opus 5 低约 40%，输出速度快 30% 以上。输入和输出每百万 token 分别为 4 和 20 美元，比 Opus 5 低 20%；缓存读取降价 60% 至 0.20 美元。默认上下文为 1M token，最大输出 128K token，始终启用自适应思考，当时上线 Claude API、Amazon Bedrock、AWS 上的 Claude Platform、Google Cloud 和 Microsoft Foundry。

**阅读价值：**当时 Pro、Max、Team 和按席位计费的 Enterprise 计划提高五小时用量上限；快速模式（研究预览）在 Claude Code 和 Claude Platform 最高提速 2.5 倍，每百万 token 输入和输出价格为 8 和 40 美元。

**证据与限制：**思考不能关闭，应省略 `thinking` 字段并用 effort 设置深度；`tool_choice` 的 `any` 和 `tool` 会返回 400，应使用 `auto` 配合严格工具调用。Claude API 和 Google Cloud 的计算机使用需 `computer_toolset_20260801` 工具集；Claude Code 的 Pro 和 Team Standard 计划当时默认改用 Opus。

[原文](https://claude.com/changelog/claude-opus-5-5)
