---
article_id: 2418ad9753f74fb88b46
source_content_hash: 34861d6c7b493e8e575b8eb811908464a182963e96180844649653587568caf6
generated_at: '2026-12-04T12:18:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 34861d6c7b493e8e575b
source_anchor: speeds up its output by as much as 2.5 times
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:18:15+00:00'
  source_content_hash: 34861d6c7b493e8e575b8eb811908464a182963e96180844649653587568caf6
  reading_scope: full_text
---

# Claude Fable 5.2 推出 Fast mode 加速输出

博客介绍 Claude Fable 5.2 的 Fast mode，可将输出速度提升最高 2.5 倍，官方称使用相同模型、质量不变。价格为输入每百万 token 16 美元、输出 80 美元。启用方式为在 Messages API 请求中设置 speed: "fast"，或在 Claude Code 2.1.321 及以上版本使用 /fast 命令。

**阅读价值：**了解 Fast mode 的定价、开启条件与具体启用方法，便于在需要更快输出时配置 API 参数或 Claude Code 命令。

**证据与限制：**信息仅来自该官方 changelog，订阅计划需消耗用量额度且须由 Team 或 Enterprise Owner 先行开启；原文未提供质量对比的评测数据。

[原文](https://claude.com/changelog/fast-mode-fable-5-2)
