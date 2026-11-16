# Qwen2-Audio：支持语音聊天与音频分析

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-08-09

Qwen2-Audio 是可同时接收音频和文本、生成文本的音频语言模型，提供无需 ASR 模块的语音聊天和带文本指令的音频分析，覆盖语音、声音与音乐等内容。博客介绍了 Qwen2-Audio-7B 和 Qwen2-Audio-7B-Instruct，并称其在 LibriSpeech、Common Voice 15、Fleurs、Aishell2、CoVoST2、Meld、Vocalsound 和 AIR-Benchmark 等评测中超过此前 Qwen-Audio 或当时的先进模型。模型通过音频编码器与 Qwen 语言模型、多任务预训练、监督微调和直接偏好优化训练，支持中文、英语、粤语、法语、意大利语、西班牙语、德语和日语等八种以上语言或方言。

### 用途

可用于语音指令理解、语音翻译、说话内容识别、声音事件分析及多轮音频问答；博客同时给出了 Hugging Face Transformers 的加载和推理示例。

### 证据与限制

性能结论来自博客列出的基准评测和示例，未提供完整表格数值或独立复现结果。博客称当前模型计划进一步支持超过 30 秒的长音频，但该能力属于后续计划；示例输出不代表所有音频条件下都正确。

[原文](https://qwenlm.github.io/blog/qwen2-audio)
