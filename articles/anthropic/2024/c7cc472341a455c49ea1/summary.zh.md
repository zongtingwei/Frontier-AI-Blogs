---
article_id: c7cc472341a455c49ea1
source_content_hash: 69f6019d53093d268b3de2d83d19953dc048e5f2439034a3bab08231a01281b1
generated_at: '2026-11-13T06:45:16+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 99a951c69ef723
source_anchor: This technique transfers knowledge from the "teacher" (Claude 3.5 Sonnet)
  to the "student" (Claude 3 Haiku)
validation: schema, Chinese text, exact source anchor, source version
---

# AWS Trainium2 上的 Claude 3.5 Haiku 与 Bedrock 模型蒸馏

文章介绍当时在 Amazon Bedrock 预览的两条优化路径：利用 Trainium2 为 Claude 3.5 Haiku 提供延迟优化推理，官方称速度最多提高60%；以 Claude 3.5 Sonnet 为教师蒸馏 Claude 3 Haiku，使其在特定任务上接近教师准确率。Bedrock 自动完成合成数据生成、训练评估及托管，公告另列优化推理定价与普通版本降价，区分两者费用。

**阅读价值：**帮助区分通用推理加速与面向特定任务的蒸馏，供高频 RAG、数据分析或实时交互场景规划验证方案和成本比较。

**证据与限制：**速度提升是官方报告的最高幅度，未披露测试条件；接近 Sonnet 的准确率仅限特定任务，不代表整体能力等同。预览状态、区域和价格均属于公告时点。

[原文](https://claude.com/resources/articles/trainium2-and-distillation)
