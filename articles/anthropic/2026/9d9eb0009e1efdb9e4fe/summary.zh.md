---
article_id: 9d9eb0009e1efdb9e4fe
source_content_hash: 4bbc885e486b43c3a20c1038f912cedb616fda3cf8b4d5fcc8297a6db6963145
generated_at: '2026-11-13T06:49:34+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: accd15ab38f6bc
source_anchor: On its hardest subset, the prior Opus model scored around 10%.
validation: schema, Chinese text, exact source anchor, source version
---

# 前沿实践：Cognition 为何信任 Claude Fable 5 通宵执行任务

文章介绍 Cognition 在 Devin 中测试 Claude Fable 5 的经验：其自建 Frontier Code 最难子集得分由此前 Opus 模型的约10%升至约30%，工程师实际试用也认可改善。受访者报告，模型曾连续工作八小时并取得进展，在迁移中明确约束、使用内部调试工具排查日志，并在故障分析中说明未知之处。团队据此看好长期运行和主动发现问题的云端代理。

**阅读价值：**为评估编程代理提供参考：结合真实代码审查、长任务持续性、迁移约束遵守情况与故障定位质量，而不只看基准分数。

**证据与限制：**证据来自 Cognition 自建评测及受访者经验，未提供完整样本量或独立复核；八小时运行是案例，未来90%会话将主动发起属于预测。

[原文](https://claude.com/resources/articles/working-at-the-frontier-how-cognition-trusts-claude-fable-5-to-work-through-the-night)
