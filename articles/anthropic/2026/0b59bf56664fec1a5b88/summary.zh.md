---
article_id: 0b59bf56664fec1a5b88
source_content_hash: 33ce1912e236c92d9c61acdf335b7cbb196bb20a207f434725fb68b3c75bc8d6
generated_at: '2026-11-13T06:33:39+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: fafc6f2b09b62a
source_anchor: many applications using Claude Platform can cut costs without giving
  up performance with three fixes
validation: schema, Chinese text, exact source anchor, source version
---

# 通过 Claude Platform 降低成本并改善性能

文章介绍三类成本优化方法：提高提示缓存命中率、清理模型升级后失效或冗余的指令，以及按任务校准推理投入。文中说明稳定前缀、缓存有效期和工具定义如何影响费用，并介绍当时用于提示审计、配置搜索和综合成本优化的 claude-api 技能命令。官方在四个公开基准上报告约24%至73%的降本结果，其中部分任务的准确率或通过率基本保持稳定。

**阅读价值：**可用于设计 API 成本排查流程：先定位缓存和令牌开销，再用任务评测比较提示、模型与 effort 配置，并保留独立测试集验证效果。

**证据与限制：**结果来自官方指定基准、模型版本及配置，不能直接外推到其他应用；部分收益依赖批处理、当时定价和缓存条件，文中评测还包含后续更新。

[原文](https://claude.com/resources/articles/reducing-cost-and-improving-performance-with-claude-platform)
