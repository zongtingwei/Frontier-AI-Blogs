---
article_id: 773d192eaa4994363ae3
source_content_hash: 115d63e03cbb2f788b0a872649ccd6339941fe0f704ea079164dbac3bca60b2e
generated_at: '2026-12-16T04:06:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 115d63e03cbb2f788b0a
source_anchor: "achieving the state-of-the-art performance on 38 out\n           \
  \                              of 60 public benchmarks"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:06:35+00:00'
  source_content_hash: 115d63e03cbb2f788b0a872649ccd6339941fe0f704ea079164dbac3bca60b2e
  reading_scope: full_text
---

# Seed1.5-VL 技术报告：多模态理解与推理基础模型

报告介绍字节跳动 Seed 团队的 Seed1.5-VL 视觉语言基础模型，由 532M 参数的 Seed-ViT 视觉编码器、MLP 适配器和约 20B 激活参数的 MoE 语言模型组成。预训练使用 3 万亿多模态 token，覆盖 OCR、视觉定位与计数、3D 空间理解、视频、STEM、GUI 等数据类别，并报告了训练损失与下游指标的幂律/对数线性缩放关系；后训练采用 SFT、RLHF、可验证奖励强化学习（RLVR）和拒绝采样微调的迭代混合方案。评测显示该模型在 60 个公开基准中的 38 个上达到当时报告的最优水平（如 MMMU 77.9、MathVista 85.6、DocVQA 96.9），在 GUI 智能体（ScreenSpot Pro 60.9、OSWorld 36.7%）和游戏任务上超过 OpenAI CUA 与 Claude 3.7 Sonnet。报告还说明训练基础设施（混合并行、负载均衡）及长视频、推理等方面的局限。

**阅读价值：**为构建视觉语言模型提供可参考的完整工程路线：视觉编码器三阶段预训练、原生分辨率与动态帧率视频编码、稀有视觉概念的数据重平衡、缩放规律分析、RLHF 与 RLVR 的混合奖励设计及训练系统优化，可用于多模态模型研发与评测方案设计。

**证据与限制：**结论基于报告自述结果：多数对比模型分数为 2025 年 4 月通过 API 自采，部分基准不可比；公开基准多已接近饱和，内部基准上 Seed1.5-VL 总分（59.3）仍低于 Gemini 2.5 Pro（61.6）。报告承认模型在不规则物体计数、3D 空间推理、组合搜索、多图推理和幻觉等方面存在明显不足；基准分数不代表实际应用效果。

[原文](https://arxiv.org/pdf/2505.07062)
