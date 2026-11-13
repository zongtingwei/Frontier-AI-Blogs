# 进一步介绍 Voice Engine 的工作原理与安全研究

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-06-07

文章介绍 Voice Engine 如何根据文本和约15秒的语音样本，通过扩散去噪生成接近样本说话方式的音频，无须针对个人微调模型。官方回顾其内部测试、预设声音产品及可信合作伙伴试用，并说明原说话者明确授权、合成声音披露、水印和主动监测等措施；当时自定义声音功能尚未广泛开放。

### 用途

有助于理解短样本语音生成与说话者专属微调的区别，并为语音产品的授权、标识和分阶段发布设计提供参考。

### 证据与限制

未提供音质、身份相似度或防滥用措施的量化测试结果；GPT‑4o 的音频能力和风险在文中另行讨论，不能直接等同于 Voice Engine。

[原文](https://openai.com/index/expanding-on-how-voice-engine-works-and-our-safety-research)
