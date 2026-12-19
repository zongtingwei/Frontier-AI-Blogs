---
article_id: 4f8ac050c532aeab7fda
source_content_hash: 44874a24318ee53876e52970fdba3f260dfe4e37c1bb60a523454c45c34c24a5
generated_at: '2026-12-19T06:55:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 44874a24318ee53876e5
source_anchor: Across 36 audio and audio-visual benchmarks, Qwen3-Omni achieves open-source
  state-of-the-art (SOTA) on 32 benchmarks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:55:18+00:00'
  source_content_hash: 44874a24318ee53876e52970fdba3f260dfe4e37c1bb60a523454c45c34c24a5
  reading_scope: full_text
---

# Qwen3-Omni 技术报告：无模态退化的端到端多模态模型

报告介绍 Qwen3-Omni-30B-A3B，一个基于 Thinker–Talker MoE 架构的端到端多模态模型，统一处理文本、图像、音频和视频并流式生成文本与语音。关键升级包括：用 2000 万小时监督音频从头训练的 AuT 音频编码器（约 0.6B 参数、12.5Hz token 率）、Talker 多 codebook 自回归生成配合 MTP 模块与轻量因果 ConvNet 替代 DiT 声码器、TM-RoPE 多模态位置编码。预训练分三阶段（编码器对齐、约 2 万亿 token 通用阶段、32,768 长上下文阶段），后训练含 SFT、强到弱蒸馏和 GSPO 强化学习。评测显示其在 36 个音频及音视频基准中 32 个达开源 SOTA、22 个达总体 SOTA，支持 119 种文本语言、19 种语音输入、10 种语音输出，音频理解可达 40 分钟，冷启动端到端首包延迟 234ms（并发 6 时升至 1172ms）。受控对比实验表明在文本预训练早期混入多模态数据可实现各模态无退化甚至互相增益。

**阅读价值：**了解统一多模态训练如何避免模态退化，可供设计多模态架构（如音频编码器、流式语音生成、位置编码）和搭建实时语音交互系统时参考；附录的音频描述（Captioner）案例可作音频字幕任务的定性参考。

**证据与限制：**报告由 Qwen 团队自报，评测基于公开基准的脚本化对比，未涉及第三方复现；Thinking 变体在 ASR/音乐理解等感知任务上反而逊于 Instruct 版；长视频理解因位置外推和上下文长度限制表现欠佳；首包延迟为理论值且随并发显著上升；非退化结论仅在 30B-A3B 单一规模上验证。模型能力以报告发布时状态为准。

[原文](https://arxiv.org/pdf/2509.17765)
