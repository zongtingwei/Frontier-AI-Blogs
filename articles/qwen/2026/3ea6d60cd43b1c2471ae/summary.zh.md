---
article_id: 3ea6d60cd43b1c2471ae
source_content_hash: b5f5b19d191bf2e0297c9a3ff627cfb5d73c67ec34ddda07260a786f312818ad
generated_at: '2026-11-19T05:31:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b5f5b19d191bf2e0297c
source_anchor: achieves state-of-the-art performance among open-sourced ASR models
  and is competitive with the strongest proprietary APIs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:35+00:00'
  source_content_hash: b5f5b19d191bf2e0297c9a3ff627cfb5d73c67ec34ddda07260a786f312818ad
  reading_scope: full_text
---

# Qwen3-ASR 技术报告：两个多语言语音识别模型与一个非自回归强制对齐模型

报告介绍 Qwen3-ASR 系列：基于 Qwen3-Omni 后训练的 Qwen3-ASR-1.7B 和 Qwen3-ASR-0.6B 两个一体化语音识别模型，支持 30 种语言加 22 种中文方言的语言识别与识别，单次推理音频最长 1200 秒，并支持流式/离线统一推理及带背景音乐的歌声转写。训练分四阶段：AuT 预训练（约 4000 万小时伪标注数据，以中英文为主）、Omni 多模态预训练（3 万亿 token）、ASR SFT（含上下文偏置与非语音数据，模型不遵循提示指令以避免指令注入）以及使用 GSPO 的强化学习（约 5 万条语音）。评测采用公开基准加内部鲁棒性套件（16 种英语口音、老年与儿童语音、极低信噪比、绕口令、多人对话等）：1.7B 版在开源 ASR 模型中达到最优，并与最强商业 API 相当，如 WenetSpeech meeting 集 CER 5.88、内部 22 方言对话 WER 15.94；0.6B 版提供最佳精度-效率折中，在并发 128 下 TTFT 低至 92ms、RTF 0.064、吞吐 2000（每秒处理 2000 秒音频，vLLM v0.14.0、bfloat16）。报告还提出 Qwen3-ForcedAligner-0.6B，首个基于大音频语言模型的非自回归强制对齐器，以槽填充方式预测词/字级时间戳，支持 11 种语言、最长 300 秒音频及跨语言场景；在人工标注测试集上累积平均偏移（AAS）32.4ms，相对其他对齐方法降低 67%~77%，长音频上优势更明显（Concat-300s 为 24.8ms，而基线大幅退化）。三个模型以 Apache 2.0 许可开源，并附推理与微调框架。

**阅读价值：**可用于了解 LALM 范式语音识别的架构与四阶段训练流程、上下文偏置与 GSPO 强化学习等具体做法；开发者可据此选型（1.7B 用于精度优先、0.6B 用于端侧与高并发）、复现流式推理与多粒度时间戳对齐，或参考其内部鲁棒性评测协议设计自己的 ASR 测试集；开源权重与代码可直接用于字幕生成、语音转写标注等场景。

**证据与限制：**性能结论主要来自官方自建内部测试集与自选基线，商业 API 结果部分由作者自行推理获得，缺乏第三方复现；Fleurs 全 30 语言设置下 1.7B 不及 Whisper-large-v3，长尾语言仍有差距；0.6B 在部分方言与多语言子集上并非最优；对齐器训练依赖 MFA 伪标签，报告自述其含噪声与系统性偏移；效率数字基于特定 vLLM 版本与单一计算资源，实际部署表现会随环境不同。

[原文](https://raw.githubusercontent.com/QwenLM/Qwen3-ASR/main/assets/Qwen3_ASR.pdf)
