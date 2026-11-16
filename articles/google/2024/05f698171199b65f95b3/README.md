# 长程多说话人语音生成技术进展

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-10-30

博客回顾SoundStream、AudioLM和SoundStorm，并介绍当时最新模型：输入对话脚本和说话人轮次标记后，可生成2分钟对话，在单枚TPU v5e上一次推理少于3秒，速度超过实时40倍。新编解码器以低至每秒600比特压缩音频，模型用分层声学子标记和专用Transformer处理逾5000个标记，经数十万小时语音预训练及较小高质量对话集微调，并用SynthID为非短暂生成音频加水印。

### 用途

为长音频编解码、长序列建模、多说话人切换和语音水印提供技术路线，也对应当时NotebookLM Audio Overviews与Illuminate的对话生成场景。

### 证据与限制

速度是特定TPU上的官方推理结果，生成依赖现成脚本和轮次标记；博客未提供独立自然度或一致性评测。流畅度、声学质量、细粒度韵律控制及视频结合仍是后续工作。

[原文](https://deepmind.google/blog/pushing-the-frontiers-of-audio-generation)
