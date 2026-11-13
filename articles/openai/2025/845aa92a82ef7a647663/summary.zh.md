---
article_id: 845aa92a82ef7a647663
source_content_hash: 25be3a72a880a3870c83e8a9f66031da358bacc61ce0fd46a813ba331339d3f5
generated_at: '2026-11-13T15:07:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 25be3a72a880a3870c83
source_anchor: We introduce gpt-oss-120b and gpt-oss-20b, two open-weight reasoning
  models available under the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:39+00:00'
  source_content_hash: 25be3a72a880a3870c83e8a9f66031da358bacc61ce0fd46a813ba331339d3f5
---

# gpt-oss-120b 与 gpt-oss-20b 开源权重模型技术报告

该报告由 OpenAI 于2025年8月发布，介绍 Apache 2.0 许可的两个开源权重推理模型：gpt-oss-120b（116.8B 总参数、5.1B 激活参数、36层）和 gpt-oss-20b（20.9B 总参数、3.6B 激活参数、24层），均为 Mixture-of-Experts transformer，MoE 权重经 MXFP4 量化，使大模型可在单张 80GB GPU 上运行、小模型在 16GB 内存系统上运行。模型在数万亿文本 token（以 STEM、代码和通用知识为主，沿用 GPT-4o 的 CBRN 预训练过滤）上预训练，知识截止2024年6月；gpt-oss-120b 训练耗时约 210 万 H100 小时。后训练采用类似 o3 的 CoT 强化学习与 harmony 聊天格式，支持低/中/高三档推理努力、浏览与 Python 工具及自定义函数调用。评测显示 gpt-oss-120b 在 AIME、GPQA、Codeforces、SWE-bench Verified（62.4%）等基准上超过 o3-mini、接近 o4-mini；HealthBench 上接近 o3。安全方面，报告用 deliberative alignment 训练拒绝与指令层级遵循；默认模型在 Preparedness Framework 三个追踪类别（生物化学、网络、AI 自我改进）均未达 High 阈值；对 gpt-oss-120b 做对抗性微调后，SAG 仍判定未达 High 能力，且已有开源模型（Qwen 3 Thinking、Kimi K2）在生物安全评测上水平相当，故认为该发布不会显著推进开源生物能力前沿。报告还指出模型在指令层级评测和 SimpleQA/PersonQA 幻觉评测上弱于 o4-mini，CoT 未做优化压力但可能含幻觉内容，不应直接展示给最终用户。

**阅读价值：**为部署或微调 gpt-oss 模型的开发者提供架构、参数量、量化方案、harmony 格式用法、工具接入方式和完整基准数值；安全团队可参考其对抗性微调评测方法论和外部专家审查流程，评估开源权重模型的滥用风险与所需额外防护。

**证据与限制：**所有性能数据为 OpenAI 自报的官方评测结果，部分基准可能代表能力下界；健康评测不构成医学建议，模型不用于诊断或治疗；Preparedness 结论基于特定威胁模型假设（技术型对手、大量算力）和文本-only 架构；指令层级与幻觉评测显示模型在该方面弱于 o4-mini，生产环境需开发者自行补充防护。

[原文](https://arxiv.org/pdf/2508.10925)
