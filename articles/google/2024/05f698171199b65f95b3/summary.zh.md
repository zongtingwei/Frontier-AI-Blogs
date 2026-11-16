---
article_id: 05f698171199b65f95b3
source_content_hash: 3afa00f6e16f5f99c81b07b122335727d5a180edd42a62090de2002cf6b9ae84
generated_at: '2026-11-16T11:12:22+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 3afa00f6e16f5f99c81b
source_anchor: Building upon this research, our latest speech generation technology
  can produce 2 minutes of dialogue
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:22+00:00'
  source_content_hash: 3afa00f6e16f5f99c81b07b122335727d5a180edd42a62090de2002cf6b9ae84
  reading_scope: full_text
---

# 长程多说话人语音生成技术进展

博客回顾SoundStream、AudioLM和SoundStorm，并介绍当时最新模型：输入对话脚本和说话人轮次标记后，可生成2分钟对话，在单枚TPU v5e上一次推理少于3秒，速度超过实时40倍。新编解码器以低至每秒600比特压缩音频，模型用分层声学子标记和专用Transformer处理逾5000个标记，经数十万小时语音预训练及较小高质量对话集微调，并用SynthID为非短暂生成音频加水印。

**阅读价值：**为长音频编解码、长序列建模、多说话人切换和语音水印提供技术路线，也对应当时NotebookLM Audio Overviews与Illuminate的对话生成场景。

**证据与限制：**速度是特定TPU上的官方推理结果，生成依赖现成脚本和轮次标记；博客未提供独立自然度或一致性评测。流畅度、声学质量、细粒度韵律控制及视频结合仍是后续工作。

[原文](https://deepmind.google/blog/pushing-the-frontiers-of-audio-generation)
