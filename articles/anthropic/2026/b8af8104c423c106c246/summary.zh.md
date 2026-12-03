---
article_id: b8af8104c423c106c246
source_content_hash: a104841ab52669a0c243090ac7b8497de9caace1adad627524e329695a941edd
generated_at: '2026-12-03T01:53:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a104841ab52669a0c243
source_anchor: 'Pricing remains the same as Opus 4.6: $5 per million input tokens
  and $25 per million output tokens.'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:53:20+00:00'
  source_content_hash: a104841ab52669a0c243090ac7b8497de9caace1adad627524e329695a941edd
  reading_scope: full_text
---

# Claude Opus 4.7 发布说明

博客介绍 Claude Opus 4.7 正式可用，相比 Opus 4.6 在复杂软件工程、指令遵循、高分辨率图像（长边最高 2,576 像素）和文件系统记忆方面有改进，并在 Finance Agent 与 GDPval-AA 评测上取得领先。模型定价与 4.6 相同（每百万输入 token 5 美元、输出 25 美元），但使用新 tokenizer，同一段输入可能多消耗约 1.0–1.35 倍 token，且高 effort 下输出更多。同时发布 xhigh effort 档位、API task budget 公测、Claude Code 的 /ultrareview 与 auto mode，并上线自动检测和拦截高风险网络安全用途的防护机制。

**阅读价值：**升级或选型前可据此评估 token 成本变化与迁移要点；开发者可参考 effort 档位、task budgets 与迁移指南来调整提示和工具链；写死旧模型宽松解释方式的提示词需按“更字面化的指令遵循”重新调优。

**证据与限制：**评测结果、内部测试与早期用户反馈均为 Anthropic 自报，官方也建议用真实流量自行测量差异；网络安全能力对比 Mythos Preview 的表述为官方说明，博客未给出具体评测数字。

[原文](https://www.anthropic.com/news/claude-opus-4-7)
