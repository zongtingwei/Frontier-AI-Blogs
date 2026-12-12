---
article_id: 4725b012f8bbb8e55340
source_content_hash: e7918c3fc6360361c8c4639a12aaa3a913b951d38ed6391d39e6820b86b2cc2c
generated_at: '2026-12-11T03:19:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e7918c3fc6360361c8c4
source_anchor: a novel large hybrid Transformer-Mamba Mixture of Experts (MoE) model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:18:59+00:00'
  source_content_hash: e7918c3fc6360361c8c4639a12aaa3a913b951d38ed6391d39e6820b86b2cc2c
  reading_scope: full_text
---

# Hunyuan-TurboS 技术报告：Mamba-Transformer 混合 MoE 架构与自适应长短思维链

报告介绍腾讯混元 Hunyuan-TurboS，一个混合 Transformer-Mamba2 的 MoE 模型，总参数 560B、激活 56B，共 128 层（64 FFN、57 Mamba2、7 Attention），采用 AMF/MF 交错块结构，Mamba2 层实现线性复杂度，Attention 用 GQA 减少 KV cache，FFN 含 1 个共享专家加 32 个专家、每 token 激活 1 共享+2 专家。模型在 16T 高质量 token 上预训练，通过 NTK-aware 位置编码将上下文从 4K 扩展到 32K 再到 256K；报告称其为首个工业部署的大规模 Mamba 架构模型。后训练包括 300 万指令的 SFT、自适应长短 CoT 融合（经教师模型 SFT 与难度自适应奖励和 CoT 压缩奖励的 RL 训练）、多轮 Deliberation Learning（以多 LLM 评审加人工专家监督迭代定位弱点并补充 SFT 数据），以及两阶段 GRPO 强化学习（先 STEM 推理 30 万条、后 16 万条通用指令）。评测方面，Hunyuan-TurboS-20250416 在 LMSYS Chatbot Arena 得分 1356、239 个模型中排前 7（中/法/西语第一），23 项自动基准平均 77.9%，数学 MATH 90.0、AIME2024 56.7；在 Arena 表现接近 DeepSeek-R1 的同时仅用其约 52.8% 的生成 token，推理框架 AngelHCF 相对纯 Transformer 的 Hunyuan-Turbo 实现约 1.8 倍加速。

**阅读价值：**可用于了解大规模混合 Mamba-Transformer 架构的具体层配比（如 5.5% Attention、44.5% Mamba2、50% FFN）、自适应长短 CoT 的训练流程与奖励设计，以及 GRPO 实现细节（token 级 KL、动态采样、组内奖励调整）和混合架构推理工程优化（Mamba kernel、fp32 状态精度），对设计高效长上下文大模型有参考意义。

**证据与限制：**数据与评测结果均来自腾讯自报，部分对比依赖 API 版本的闭源模型，自动基准与 Arena 分数会随时间变化；token 效率对比基于约 6k 条、30% STEM 加 70% 通用数据的自建测试集；基准分数反映特定评测设置，不代表真实场景或安全性全面结论。

[原文](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan-TurboS/main/Hunyuan-Turbos_Report.pdf)
