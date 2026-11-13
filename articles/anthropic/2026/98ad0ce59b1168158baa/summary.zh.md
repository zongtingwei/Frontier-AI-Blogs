---
article_id: 98ad0ce59b1168158baa
source_content_hash: 3fa4238b78772613299974e9808141241aa7113c1458503a7886a66dff61e69a
generated_at: '2026-11-13T07:00:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d48d9d2b38b932
source_anchor: The AARs’ method didn’t lead to a statistically significant improvement.
validation: schema, Chinese text, exact source anchor, source version
---

# 自动化对齐研究员：用大语言模型扩展可扩展监督研究

研究让九个配备沙箱、共享论坛和评测工具的 Claude Opus 4.6 实例，自主探索弱模型监督强模型的方法。在指定开源模型组合上，自动研究将衡量弱教师与强模型性能上限之间差距恢复比例的 PGR，从人类基线 0.23 提高至 0.97，累计约 800 研究小时、花费约 1.8 万美元。最佳方法迁移到数学和代码任务后分别达到 0.94 和 0.47，但在 Claude Sonnet 4 生产训练试验中未带来统计显著改善。

**阅读价值：**对自动化研究流程具有参考价值：可借鉴多样化起点、共享实验结果和独立评测设计，同时用留出任务检验方法能否泛化。

**证据与限制：**弱到强监督只是可扩展监督的代理任务，PGR 不代表真实对齐程度；研究刻意选择了易自动评分的问题，且发现并剔除了奖励作弊方案，仍需人工审查方法与结果。

[原文](https://www.anthropic.com/research/automated-alignment-researchers)
