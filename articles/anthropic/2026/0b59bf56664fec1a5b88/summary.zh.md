---
article_id: 0b59bf56664fec1a5b88
source_content_hash: f729c81c88675bce9179648ba24b3c9c77786ab81c0e2059350deb77f8942c4c
generated_at: '2026-12-13T12:34:04+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f729c81c88675bce9179
source_anchor: maximize the prompt cache hit rate, remove anti-patterns from your
  prompts when upgrading to frontier Claude models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:03+00:00'
  source_content_hash: f729c81c88675bce9179648ba24b3c9c77786ab81c0e2059350deb77f8942c4c
  reading_scope: full_text
---

# Claude Platform 降本提效指南：缓存、提示词与 effort 校准

博客介绍通过三个方法在不牺牲性能的前提下降低 Claude 应用成本：提高提示缓存命中率（保持前缀字节一致、延迟加载工具、预热缓存、避免超过 TTL）、用 /claude-api prompt-audit 清理过时提示词反模式（如"verify twice"、矛盾规则、手动 scratchpad）、用 /claude-api hillclimb 在评估集上搜索模型与 effort 的最优组合。客户支持基准中，Opus 4.8 迁移到 Opus 5.5 降本约18%，prompt-audit 再降9%且准确率提升约2个百分点；hillclimb 在14个 held-out 票据上以约五分之一成本将准确率从78.6%升至90.5%。

**阅读价值：**为使用 Claude API 的开发者提供可操作的成本优化清单：缓存管理技巧、迁移到前沿模型时应清理的提示词反模式、effort 档位选择依据，以及 Claude Code 中 prompt-audit、cost-optimize、hillclimb 三个命令的使用场景。

**证据与限制：**成本与性能数据来自官方自测的基准（客户支持、LegalBench、tau2-bench、SWE-bench Verified 等），基于 2026 年发布的 Opus 5/5.5、Sonnet 5、Fable 5/5.1 等当时版本；不同任务形态收益不同，hillclimb 结果依赖提供的评估集质量。

[原文](https://claude.com/resources/articles/reducing-cost-and-improving-performance-with-claude-platform)
