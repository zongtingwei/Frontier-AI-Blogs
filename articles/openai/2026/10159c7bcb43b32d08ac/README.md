# GPT-6.3 Astra 为 3D 世界生成与分层音效的方法

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-29

博客介绍在 ChatGPT 和 Codex 中，描述场景后 GPT-6.3 Astra 会为每个声音写提示词，并发给新的音频模型生成高保真立体声片段；Astra 还能听生成片段并据此改进提示词、请求重录。文中给出三个示例：用音频与视频理解分析国际空间站图纸、宇航员视频和录音重建的 Weightless，含基于 HRTF 的 WebAssembly 双耳渲染器；Thomas Ricouard 的 Afterlight 用卷积混响和水面上下交叉淡入实现水下音效；Justin Ankrom 的 Razorline 用分段录音和呼吸声营造翼装飞行氛围。

### 用途

可用作浏览器 3D 场景空间音频的实现参考，了解提示词分层生成、按听感迭代重录、Web Audio API 实时混音等具体做法，三个示例均提供可在线体验的链接。

### 证据与限制

内容为 OpenAI 官方博客对自家工具与三个示例项目的展示，效果描述来自官方与作者自述；双耳渲染、卷积混响等实现细节仅在这些示例项目中验证，未给出第三方评测数据。

[原文](https://developers.openai.com/blog/how-to-make-your-3d-worlds-sound-better)
