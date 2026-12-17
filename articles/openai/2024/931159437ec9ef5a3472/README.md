# Voice Engine 技术原理与安全研究说明

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-06-07

博客介绍 Voice Engine 的技术原理：基于文本转语音（TTS）模型，仅需一段文本和 15 秒语音样本即可生成类人音频，无需针对特定说话人微调，而是通过扩散过程从随机噪声逐步去噪生成。该模型于 2022 年底开发，2023 年 9 月用于 ChatGPT 语音模式，同年 11 月驱动 TTS API 的六个预设声音，2024 年 3 月向少量可信合作伙伴预览自定义语音功能。博客还说明了安全措施：测试伙伴须遵守禁止未经同意模仿、须获得原说话人明确许可并向听众披露 AI 语音的使用政策，并采用水印和主动监测等技术。

### 用途

了解 Voice Engine 的生成机制（15 秒样本加文本、扩散去噪、无微调）、官方时间线（ChatGPT Voice Mode、TTS API、合作伙伴试点），以及当时的安全约束与部署范围，可用于评估合成语音技术的应用与风险背景。

### 证据与限制

博客明确说明 Voice Engine 当时尚未广泛开放，自定义语音仅向小规模可信伙伴预览；安全措施和水印为当时官方报告，实际效果未提供独立验证；GPT-4o 相关风险与缓解措施仅预告将在后续 system card 中说明。

[原文](https://openai.com/index/expanding-on-how-voice-engine-works-and-our-safety-research)
