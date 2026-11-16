# Gemma 4 12B：无编码器统一多模态模型

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-03

Gemma 4 12B被介绍为面向笔记本本地运行的中型多模态模型，采用无多模态编码器架构，让视觉和音频输入直接进入语言模型骨干，并原生支持音频。官方称其基准表现接近26B MoE模型，可在16GB显存或统一内存设备上运行，采用Apache 2.0许可并配备多token预测草稿器；视觉侧使用轻量嵌入模块，音频侧将原始信号投影到文本token相同空间。文章称Gemma 4系列下载量已超过1.5亿次，并列出本地运行、权重下载、推理集成和云端部署路径。

### 用途

适合评估消费级设备上的本地多模态推理、视觉和音频输入架构，以及通过Hugging Face、Kaggle、llama.cpp、MLX、SGLang或vLLM进行集成。

### 证据与限制

性能和效率结论来自官方基准与介绍，未给出完整测试设置；“超过1.5亿次下载”是Gemma 4系列的官方累计表述，不等同于Gemma 4 12B单模型下载量或实际用户数。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b)
