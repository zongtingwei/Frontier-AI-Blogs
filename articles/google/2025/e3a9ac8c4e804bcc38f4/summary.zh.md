---
article_id: e3a9ac8c4e804bcc38f4
source_content_hash: 5347f30a0b836660f518f015178256699353f57a518cc67a3d48aa3cd770fb71
generated_at: '2026-11-19T05:31:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5347f30a0b836660f518
source_anchor: adapting a pretrained decoder-only model into an encoder-decoder model,
  and extends it from text-only regime to multimodal based on the Gemma 3
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:34+00:00'
  source_content_hash: 5347f30a0b836660f518f015178256699353f57a518cc67a3d48aa3cd770fb71
  reading_scope: full_text
---

# T5Gemma 2 技术报告：基于 Gemma 3 适配的多模态长上下文编码器-解码器模型

报告介绍 T5Gemma 2，Google DeepMind 的轻量开放编码器-解码器模型系列，沿用 T5Gemma 的适配方法：从预训练的 decoder-only Gemma 3 检查点初始化参数，用 UL2 目标在约 2T token 上预训练，输入/输出序列最长 16K，并采用位置插值扩展上下文。视觉侧复用 Gemma 3 的 400M SigLIP 编码器（冻结，图像转为 256 个 embedding token）并仅输入编码器。报告提出两项效率改进：编码器与解码器共享全部词嵌入（tied embedding，参数减少约 10.5%、质量基本不变），以及将解码器自注意力和交叉注意力合并为单一模块（参数减少 6.5%、平均质量下降约 0.3 分）。模型分 270M-270M、1B-1B、4B-4B 三个规格，在推理、代码、多语言、多模态和长上下文五类基准上评测：预训练性能与 Gemma 3 相当或更好，仅做轻量蒸馏微调（无 RL）的后训练性能普遍超过 Gemma 3；文本-only 基座可适配出多模态能力，长上下文（最高 128K，RULER 128K 4B-4B 达 57.6）显著优于 Gemma 3 与前代 T5Gemma。

**阅读价值：**了解如何将 decoder-only 预训练模型适配为多模态、长上下文的编码器-解码器架构，包括 UL2 去噪任务配置、嵌入共享与合并注意力的消融数据（Table 1、Table 3），以及编码器-解码器结构在长上下文信息检索上的优势证据；报告指出 EmbeddingGemma 曾基于该检查点训练文本检索嵌入模型。三个预训练检查点已开放，可用于复现、微调和嵌入模型研究。

**证据与限制：**预训练序列长度仅 16K，128K 长上下文依赖位置插值；后训练仅做轻量监督微调与蒸馏、未用 RL，报告称其后训练结果应视为下限。仅“仅全局层交叉注意力”的省参方案导致平均约 1.3 分下降而被放弃。评测遵循 Gemma 3 设定，部分 VQA 结果（标 * 的 DocVQA、InfoVQA 等）为近似值，不能跨论文直接比较。

[原文](https://arxiv.org/pdf/2512.14856)
