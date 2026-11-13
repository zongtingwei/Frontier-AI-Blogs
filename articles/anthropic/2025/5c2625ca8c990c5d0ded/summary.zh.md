---
article_id: 5c2625ca8c990c5d0ded
source_content_hash: 43c2eb293f21aa32db55040ce0c9e951eabb57dd7a1f61bab7501d440655ff38
generated_at: '2026-11-13T06:28:42+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 04cc55a7688e7c
source_anchor: when the model learns from dangerous examples, only the dedicated "removable"
  parameters get updated
validation: schema, Chinese text, exact source anchor, source version
---

# 超越数据过滤：通过知识定位移除大语言模型能力

文章提出选择性梯度掩码（SGTM）：训练时让标记为危险的样本只更新指定参数，随后将这些参数置零，以移除目标知识并保留其他能力。在2.54亿参数模型的维基百科生物学知识实验中，该方法比宽松或严格数据过滤取得更好的保留与遗忘权衡，恢复基线生物学表现所需的微调步数为RMU的7倍。双语实验还发现，未标记的目标内容也会倾向于更新指定参数，为抵抗标签遗漏提供了机制解释。

**阅读价值：**为研究预训练阶段的知识移除提供参考，尤其适合比较标签噪声、相邻领域知识保留、计算开销与再训练恢复难度之间的权衡。

**证据与限制：**实验最大模型仅2.54亿参数，主要依据损失指标，未直接验证危险能力基准或MoE架构；7倍结果来自特定微调设置，不能等同于全面安全性。推理时补入相关知识仍可能绕过参数中的知识移除。

[原文](https://alignment.anthropic.com/2025/selective-gradient-masking)
