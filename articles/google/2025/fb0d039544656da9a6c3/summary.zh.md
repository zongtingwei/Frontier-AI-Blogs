---
article_id: fb0d039544656da9a6c3
source_content_hash: 5ae949ac289b572555bed37111a9b70dd9a51a7341ad765982f4918b68a598e7
generated_at: '2026-11-16T15:46:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5ae949ac289b572555be
source_anchor: we train and release an open suite of JumpReLU sparse autoencoders
  (SAEs) and skip-transcoders on all layers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:05+00:00'
  source_content_hash: 5ae949ac289b572555bed37111a9b70dd9a51a7341ad765982f4918b68a598e7
  reading_scope: full_text
---

# Gemma Scope 2 技术报告：Gemma 3 全系列开源稀疏自编码器与转码器套件

报告介绍 Google 于 2025-09-16 发布的 Gemma Scope 2：一套基于 JumpReLU 架构的开源稀疏自编码器（SAE）、skip transcoders 及多层模型（weakly causal crosscoders 与 cross-layer transcoders），覆盖 Gemma 3 系列 270M、1B、4B、12B、27B 所有层与子层，权重以 CC-BY-4.0 许可在 HuggingFace 发布，用于支持可解释性与电路级研究。训练在 Gemma 3 预训练分布文本上，指令微调版本 SAE 从对应预训练 SAE 初始化、再用基于开源用户提示数据集（OpenAssistant/oasst1、LMSYS-Chat-1M）的模型 rollout 数据微调；采用二次 L0 惩罚、直接频率惩罚及端到端（KL 正则化）微调等方法。多层模型通过单层模型权重前缀去重策略初始化，并配合稀疏核与极端模型分片将 FLOPs 从 O(layers²) 降至近似 O(layers)。评测用 delta LM loss 与 FVU 衡量稀疏度-保真度权衡，用自动可解释性系统评估 latent：低频 latent 更可解释；带仿射 skip 连接的 CLT 在归因图稀疏性和 FVU 上均优于不带 skip 的单层 transcoders；高频（>10%）latent 可通过密集惩罚完全消除。报告还列出开放问题，包括越狱检测、幻觉与不忠实思维链分析、steering 对比及 SAE 红队测试等研究方向。

**阅读价值：**为可解释性研究者提供 Gemma 3 全系列、全部层与子层的开源 SAE/转码器权重与工具，可直接用于电路分析、latent 可视化、模型行为调试，以及报告第 5 节列出的越狱检测、幻觉分析等应用研究；训练与初始化策略（如多层模型从单层模型初始化、BatchTopK 转 JumpReLU 推理）可供自行训练 SAE 的团队参考。

**证据与限制：**报告指出目前对 SAE 质量尚无公认可靠指标，评测依赖 delta LM loss、FVU 和自动可解释性系统而非人工评估；评测默认在 Gemma 3 预训练分布数据上进行；模型针对 Gemma 3 训练，结论是否适用于其他模型未验证；所列安全应用（越狱检测、幻觉分析等）为研究建议，报告未给出实际应用效果验证。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf)
