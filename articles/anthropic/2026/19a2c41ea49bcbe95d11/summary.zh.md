---
article_id: 19a2c41ea49bcbe95d11
source_content_hash: 1e63c0da45d1026f3a3ecfdb33503d7109b1f49c9acab9399b6c9904aedd4dd1
generated_at: '2026-12-13T12:34:21+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1e63c0da45d1026f3a3e
source_anchor: This prevents prior irrelevant context from being sent back to the
  model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:21+00:00'
  source_content_hash: 1e63c0da45d1026f3a3ecfdb33503d7109b1f49c9acab9399b6c9904aedd4dd1
  reading_scope: full_text
---

# 提高 Claude Code 会话的 token 使用效率

博客介绍 Claude Code 会话的成本构成：token 价格由模型、输入/输出类型和是否命中 prompt 缓存决定，输出 token 约为输入的 5 倍，缓存读取为输入价格的 0.1 倍。会话成本取决于进入上下文的 token 数、停留的轮数及并行上下文数量。官方给出具体做法：任务间运行 /clear、避免会话中途切换 /model 或 /effort（会破坏缓存前缀）、用 @-mention 直接附带文件省去 Read 调用、给嘈杂命令加静默参数或交给 subagent、新会话运行 /context 检查预载内容、离开前先 /compact 以利用尚未过期的缓存。

**阅读价值：**可直接照做降低 Claude Code 用量与订阅限额消耗：明确 /rewind 优于 /compact、缓存过期时间（订阅 1 小时、API 默认 5 分钟）、超过 30000 字符的命令输出会写入文件、可用 MAX_THINKING_TOKENS=0 关闭思考、用 /autocompact 200k 恢复自动压缩。

**证据与限制：**内容基于博客发布时的 Claude Code 定价与缓存机制描述，缓存时长、版本功能（如 v2.1.221+ 的 /autocompact）可能随版本变化；文中价格倍数（5x、0.1x、2x）为官方说明，具体计费以官方现行价格为准。

[原文](https://claude.com/resources/articles/maximizing-the-value-of-your-claude-code-sessions)
