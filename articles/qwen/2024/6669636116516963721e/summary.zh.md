---
article_id: 6669636116516963721e
source_content_hash: e6cdc327d7cd55cba6ab4d88bfd0a3cf22451507a8746826b9f26c1a5bf0e6b1
generated_at: '2026-11-16T13:01:50+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: e6cdc327d7cd55cba6ab
source_anchor: Qwen2-Audio, the next version of Qwen-Audio, which is capable of accepting
  audio and text inputs and generating text outputs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:01:50+00:00'
  source_content_hash: e6cdc327d7cd55cba6ab4d88bfd0a3cf22451507a8746826b9f26c1a5bf0e6b1
  reading_scope: full_text
---

# Qwen2-Audio：支持语音聊天与音频分析

Qwen2-Audio 是可同时接收音频和文本、生成文本的音频语言模型，提供无需 ASR 模块的语音聊天和带文本指令的音频分析，覆盖语音、声音与音乐等内容。博客介绍了 Qwen2-Audio-7B 和 Qwen2-Audio-7B-Instruct，并称其在 LibriSpeech、Common Voice 15、Fleurs、Aishell2、CoVoST2、Meld、Vocalsound 和 AIR-Benchmark 等评测中超过此前 Qwen-Audio 或当时的先进模型。模型通过音频编码器与 Qwen 语言模型、多任务预训练、监督微调和直接偏好优化训练，支持中文、英语、粤语、法语、意大利语、西班牙语、德语和日语等八种以上语言或方言。

**阅读价值：**可用于语音指令理解、语音翻译、说话内容识别、声音事件分析及多轮音频问答；博客同时给出了 Hugging Face Transformers 的加载和推理示例。

**证据与限制：**性能结论来自博客列出的基准评测和示例，未提供完整表格数值或独立复现结果。博客称当前模型计划进一步支持超过 30 秒的长音频，但该能力属于后续计划；示例输出不代表所有音频条件下都正确。

[原文](https://qwenlm.github.io/blog/qwen2-audio)
