---
article_id: 4f8ac050c532aeab7fda
source_content_hash: ded6b4f201559ec037911cc0590741fed0e0508f3aae2074584de41d33e20de9
generated_at: '2026-12-11T03:18:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ded6b4f201559ec03791
source_anchor: Across 36 audio and audio-visual benchmarks, Qwen3-Omni achieves open-
  source state-of-the-art (SOTA) on 32 benchmarks and overall SOTA on 22
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:18:38+00:00'
  source_content_hash: ded6b4f201559ec037911cc0590741fed0e0508f3aae2074584de41d33e20de9
  reading_scope: full_text
---

# Qwen3-Omni 技术报告：无模态退化的全模态 Thinker–Talker MoE 模型

该报告介绍 Qwen3-Omni 系列全模态模型（含 Qwen3-Omni-30B-A3B、Thinking、Flash 及音频 Captioner），采用 Thinker–Talker MoE 架构统一处理文本、图像、音频与视频。音频侧用基于 2000 万小时监督音频从头训练的 AuT 编码器（约 0.6B 参数，token 率 12.5Hz），语音生成采用多码本自回归预测加轻量因果 ConvNet（Code2Wav），替代分块扩散，冷启动下端到端首包延迟理论值为 234 ms（音频）。预训练分三阶段（编码器对齐、约 2 万亿 token 的通用阶段、32,768 长上下文阶段），后训练包括 SFT、强到弱蒸馏、GSPO 强化学习及 Talker 四阶段训练。评测显示：在 36 个音频及音视频基准中 32 个达开源 SOTA、22 个达总体 SOTA；支持 119 种文本语言、19 种语音理解与 10 种语音生成语言，单实例可处理最长约 40 分钟音频。控制变量对比实验表明早期混合多模态预训练可在文本与视觉能力上与同规模单模态模型持平。

**阅读价值：**可用于了解全模态统一训练如何在避免模态退化下实现低延迟流式语音交互；报告中预训练分阶段策略、多码本流式语音生成、不同并发下的首包延迟分解表（234/728/1172 ms 对应 1/4/6 并发）以及无退化控制的对照实验设计，对构建低延迟语音系统和多模态训练方案有直接参考价值；三个 30B-A3B 变体以 Apache 2.0 开源，可复现评测。

**证据与限制：**延迟数据为 vLLM 框架下特定算力配置的理论计算值，随并发显著上升（6 并发音频达 1172 ms）；模型自报在长视频基准（Video-MME、LVBench）表现欠佳，归因于位置外推能力与上下文长度限制；Thinking 变体在 ASR/音乐理解等感知任务上反而低于 Instruct 版；无退化结论基于单一样本量的 30B-A3B 规模对照实验，作者未在其他规模全面验证；与闭源模型的比较依赖各自公开评测设置。

[原文](https://arxiv.org/pdf/2509.17765)
