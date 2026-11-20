# GPT-Live 多语言与地区口音语音代理提示指南

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-19

博客介绍 GPT-Live 语音代理在跨语言和地区场景下的构建方法：先从内置语音库（如巴西葡语 Bossa/Tempo、印地语 Nira）选择合适的语音，或用 prompt-to-voice 从文本描述生成合成语音，符合条件的客户也可基于同意录音创建自定义语音。文中给出印地语影响英语、西班牙中部/北部 Castilian 口音、迪拜城市阿拉伯语三个示例及配套 session instructions，并建议测试应用实际会说的内容，包括专有名词发音、印度 lakh/crore 数字读法、编号更正和混合语言对话。

### 用途

为开发多语言或地区口音语音代理的工程师提供可操作的配置步骤：语音选择与生成参数、script_hint 用法、单语言与多语言 session 提示模板，以及一套具体测试用例清单（发音、数字习惯、订正流程、语种切换）。

### 证据与限制

博客介绍的语音描述与 session 提示只能引导口音，不保证每句回复保持该口音，需双向测试包括会话重连后；地区语音描述针对特定变体（如半岛西班牙语 s/z 区分）并非普遍适用；语音创建不适用 Zero Data Retention，且基于录音的语音需取得说话人明确同意及使用权利，须向听众说明为 AI 生成语音。

[原文](https://developers.openai.com/blog/prompting-multilingual-voice-agents)
