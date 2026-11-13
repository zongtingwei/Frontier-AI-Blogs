---
article_id: 6c6daf70e2163515b32f
source_content_hash: bba9fdb09ee2a49bcd85ac19d4787ddda1aefec42f148b4c63b1aee4a653a808
generated_at: '2026-11-13T15:47:34+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: bba9fdb09ee2a49bcd85
source_anchor: tasks are jointly represented as a sequence of tokens to be predicted
  by the decoder
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:34+00:00'
  source_content_hash: bba9fdb09ee2a49bcd85ac19d4787ddda1aefec42f148b4c63b1aee4a653a808
---

# Whisper：通过大规模弱监督实现稳健语音识别

报告研究以68万小时互联网音频及配对文本训练Whisper的方法，通过过滤机器生成字幕、检查语言匹配和文本去重改善数据质量，采用编码器—解码器Transformer及统一任务标记，联合学习多语言转写、译为英语、语言识别和语音活动检测，并以30秒音频片段训练，评估时不针对各基准微调。官方报告，在统一文本标准化后，与LibriSpeech表现相近的监督模型相比，Whisper在跨数据集比较中的平均相对错误率降低55.2%，CoVoST2译英任务达到29.1 BLEU，在强酒吧背景噪声及七个长音频数据集上也表现出较强适应性，但VoxPopuli和语言识别结果落后于部分既有系统。规模消融显示增加数据和模型容量通常改善结果，大模型的多语言多任务训练可由负迁移转为正迁移，但英语识别收益趋缓；长音频仍需滑动窗口、时间戳和解码启发式，在25段英语录音上接近专业人工转写的结果，不能推广为所有语言和场景均达到人类水平。

**阅读价值：**可为构建无需逐域微调的语音转写与译英系统提供方法参考；报告的跨数据集、加噪、长音频和人工转写对照，可用于设计部署前评估，并检查文本标准化对错误率比较的影响。

**证据与限制：**训练数据偏重英语，部分语言数据稀少且存在语言误标；模型仍会重复、漏词或生成与音频无关的文本。文本标准化对部分数据集上的Whisper更有利，MLS结果不能直接据此宣称领先；商业服务比较限于2022年9月1日的默认设置，且其训练数据重叠情况未知。报告除特别说明外已更新为Large V2结果，该版本同时改变训练时长和正则化，不能将差异全部归因于模型规模。

[原文](https://cdn.openai.com/papers/whisper.pdf)
