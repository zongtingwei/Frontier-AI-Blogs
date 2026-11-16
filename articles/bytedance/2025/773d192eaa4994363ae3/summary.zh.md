---
article_id: 773d192eaa4994363ae3
source_content_hash: 19562d47957f44f4a1f6684a2eae016a93ddca5b4f1b96e32585c9fcb4efe8be
generated_at: '2026-11-16T15:43:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 19562d47957f44f4a1f6
source_anchor: 'achieving the state-of-the-art performance on 38 out

  of 60 public benchmarks'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:03+00:00'
  source_content_hash: 19562d47957f44f4a1f6684a2eae016a93ddca5b4f1b96e32585c9fcb4efe8be
  reading_scope: full_text
---

# Seed1.5-VL 技术报告：字节跳动视觉语言基础模型

报告介绍字节跳动 Seed 团队发布的 Seed1.5-VL，该模型由 532M 参数的 Seed-ViT 视觉编码器、MLP adapter 和 20B 激活参数的 MoE 语言模型组成。预训练在约 3 万亿多模态 token 上分三阶段进行（先冻结主干训练 MLP adapter，再全参数训练 3T token，最后扩展序列长度至 131,072），并针对 OCR、视觉定位、计数、3D 空间理解、视频和 GUI 构建了大规模数据合成管线；后训练采用 SFT 加 RLHF 与可验证奖励（RLVR）的混合强化学习，并经四轮拒绝采样迭代更新。评测显示该模型在 60 个公开基准中的 38 个达到报告所称 SOTA，包括 DocVQA 96.9、MathVista 85.6（thinking 模式）、MMMU 77.9；在 GUI agent 任务（ScreenSpot-Pro 60.9、OSWorld 36.7%）和 14 个 Poki 游戏上优于 OpenAI CUA 与 Claude 3.7 Sonnet。报告还给出 OCR/grounding 子类别训练损失的幂律 scaling 关系及损失与下游指标的 log-linear 关联，预训练消耗约 130 万 H800 GPU 小时。模型当时通过火山引擎（Volcano Engine）API 提供。

**阅读价值：**为构建多模态模型提供可复用的参考：包括原生分辨率视觉编码器的三阶段预训练方案、动态帧-分辨率视频采样与时间戳 token 设计、针对稀有视觉概念的数据重平衡策略、混合 RLHF/RLVR 训练配方，以及面向视觉编码器-LLM 不对称架构的混合并行与负载均衡训练基础设施细节，可用于指导 VLM 数据管线和评测体系搭建。

**证据与限制：**结果为报告自报数据，部分竞品分数为 2025 年 4 月经 API 自采或引用公开报告；内部基准包含专有数据，无法独立复核。模型在精细计数、3D 空间想象、组合搜索类推理和幻觉抑制等方面仍存在明显失败案例，报告对这些限制如实列出。scaling 外推与指标预测仅在局部区间成立，属参考性分析。

[原文](https://arxiv.org/pdf/2505.07062)
