# SynthID 为 AI 生成文本与视频添加水印

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-05-14

博客介绍当时将 SynthID 扩展到 Gemini 文本及 Veo 视频：文本端在生成时调制 token 概率，以用词和分数模式识别水印；视频端把肉眼不可见的水印嵌入每一帧像素，并覆盖 VideoFX 上 Veo 生成的视频。文本水印适合较长、多样的回答，可承受裁切、少量改词和轻度改写，但当时计划夏季开源文本方案。

### 用途

为生成产品选择内容标识机制提供具体原理和部署边界，也可据此设计与分类器等其他检测方法互补的流程。

### 证据与限制

彻底重写或翻译会大幅降低置信度，事实性、低变化回答效果较弱；它不是识别 AI 内容的万能方案，也不能直接阻止有动机的攻击者。

[原文](https://deepmind.google/blog/watermarking-ai-generated-text-and-video-with-synthid)
