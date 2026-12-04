---
article_id: beb751d6e9d92dfef99a
source_content_hash: f69ae629c4735f3b028366a52173a8d0e617d6e151843be8083cca62f346347a
generated_at: '2026-12-04T12:15:54+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f69ae629c4735f3b0283
source_anchor: The change reaches chats gradually, and existing chats can switch later
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:54+00:00'
  source_content_hash: f69ae629c4735f3b028366a52173a8d0e617d6e151843be8083cca62f346347a
  reading_scope: full_text
---

# Claude Enterprise Analytics API 调整会话计数规则

博客介绍，Claude Enterprise Analytics API 将统一 Chat and Cowork 中会话的起点改为：每个 UTC 日 Claude 首次在该聊天成功运行 Bash 命令或创建、编辑文件，并计至当日结束；旧规则是在聊天进入 Claude 运行代码的 Cowork 云沙盒后计为会话，后续日期也如此。变更逐步覆盖聊天，会话、消息、用户活动中的聊天数及其他计数可能升降，非 Anthropic 制作技能的部分支出也可能被漏报。

**阅读价值：**用于解释分析数据在规则切换前后的波动，并按发布说明逐项核对受影响字段，避免把计数变化直接理解为使用行为变化。

**证据与限制：**现有聊天可能晚于新聊天切换，切换前仍用旧规则；历史活动不会重算，API 也不标明某聊天采用了哪条规则。技能支出数字可能偏低，具体字段变化须查发布说明。

[原文](https://claude.com/changelog/analytics-api-session-counting)
