# Prompting GPT-Live 多语言与地区口音语音代理开发指南

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-19

博客介绍如何为 GPT-Live 语音应用选择合适的音色和会话指令，以覆盖不同语言和地区口音，如印度英语、西班牙中部/北部卡斯蒂利亚语和迪拜阿拉伯语。内容涵盖内置音色表（含 Bossa、Nira 等）、prompt-to-voice 生成语音时的描述写法与 script_hint 示例、录音创建自定义音色的授权要求，以及测试建议：地名与专有名词发音、印度 lakh/crore 数字读法、预订码更正、混语言切换等边界场景。

### 用途

可直接参考的会话指令模板（西班牙语购物助手、阿拉伯语-英语双语策略、印地语敬语示例），以及一套可复用的语音监听测试清单，用于验证发音、数字习惯、标识符读回和语言切换行为。

### 证据与限制

口音由语音描述和会话提示引导，无法保证每条回复都保留目标口音，需双向测试切换（包括会话重连后）。语音描述针对特定地区变体（如 Peninsular Castilian 的 s/z 区分），并非适用于所有西班牙语区；录音创建自定义音色需明确授权，且语音创建不适用于 Zero Data Retention。

[原文](https://developers.openai.com/blog/prompting-multilingual-voice-agents)
