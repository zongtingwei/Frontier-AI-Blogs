---
article_id: 2b132b9f05ef7a4e30d5
source_content_hash: 7e2043f4b321d3eebecdc4a89f3a7805f3b1954a5bb2a7be1b1451c493c51043
generated_at: '2026-11-13T07:45:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c65d6c471e201
source_anchor: Input audio is split into 30-second chunks, converted into a log-Mel
  spectrogram
validation: schema, Chinese text, exact source anchor, source version
---

# Whisper 语音识别模型介绍

文章介绍并开源 Whisper，使用从网络收集的68万小时多语言、多任务监督数据训练，支持多语言转录和译为英语。其编码器—解码器 Transformer 将音频按30秒切分，并利用特殊标记控制识别语言、时间戳及翻译任务；官方报告其跨数据集零样本评测比所比较的专用模型少50%错误，但在 LibriSpeech 上未超越专门优化的模型。

**阅读价值：**为语音界面、跨语言转录和鲁棒语音处理研究提供模型结构、训练思路及当时公开的代码与模型入口。

**证据与限制：**跨数据集结果不能视为所有语言和场景均有相同提升；文中强调译为英语，未证明任意语言之间的翻译能力。

[原文](https://openai.com/index/whisper)
