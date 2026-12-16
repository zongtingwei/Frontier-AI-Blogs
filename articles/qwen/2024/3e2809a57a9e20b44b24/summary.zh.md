---
article_id: 3e2809a57a9e20b44b24
source_content_hash: 4281ad099f273f2fceb6243480c1bc5dea7ffe9b794433381828a1f9b49192ff
generated_at: '2026-12-16T04:24:04+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4281ad099f273f2fceb6
source_anchor: capable of accepting various audio signal inputs and per- forming audio
  analysis or direct textual responses
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:24:04+00:00'
  source_content_hash: 4281ad099f273f2fceb6243480c1bc5dea7ffe9b794433381828a1f9b49192ff
  reading_scope: full_text
---

# Qwen2-Audio 技术报告：大规模音频-语言模型的训练与评测

报告介绍阿里 Qwen 团队的大规模音频-语言模型 Qwen2-Audio，可接收多种音频信号输入并针对语音指令生成文本回应。模型以 Whisper-large-v3 初始化音频编码器，以 Qwen-7B 为语言模型基座，总参数量 8.2B；音频重采样至 16kHz，转为 128 通道梅尔频谱，经步长为二的池化后每帧约对应 40ms 原始音频。训练分三阶段：预训练阶段用自然语言提示替代此前的层级标签并扩大数据量；SFT 阶段以高质量指令数据训练音频分析（audio analysis）与语音聊天（voice chat）两种交互模式，两模式联合训练、无需系统提示切换；最后用 DPO 基于人工标注的优劣回复对优化事实性与行为对齐。评测覆盖 13 个数据集，包括 ASR（Librispeech、Aishell2、Fleurs zh、Common Voice 15）、CoVoST2 语音翻译、Meld 语音情感识别、VocalSound 声音分类及 AIR-Bench 聊天基准。无需任务特定微调，模型在 Librispeech test-clean/test-other 达 1.6%/3.6% WER，CoVoST2 七个翻译方向均超基线，并在 Aishell2、Fleurs-zh、VocalSound 与 AIR-Bench chat 上取得当时最优，AIR-Bench 四个子集得分 7.18/6.99/6.79/6.77，超过 Gemini-1.5-pro 等。报告还展示了语音、环境声、音乐分析及混合音频鲁棒性案例。

**阅读价值：**了解 2024 年音频-语言模型的三阶段训练方案（自然语言提示预训练、SFT、DPO）与双模式交互设计；报告中的基准数值与对比表可用于复现实验设计或为音频理解模型选型、评测基准搭建提供参考。

**证据与限制：**结果为报告发布时（2024 年 7 月，arXiv:2407.10759）的自报评测，AIR-Bench 由 GPT-4 自动评分，Gemini-1.5 因安全过滤缺失约 1/5 样本；Common Voice 15 非 zero-shot 而 Whisper 为 zero-shot，对比不完全对等；训练数据量以小时图给出但未列全部细节，部分对比模型缺少相应结果。

[原文](https://arxiv.org/pdf/2407.10759)
