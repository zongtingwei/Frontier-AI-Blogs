---
article_id: ae9f706a66d5f1b1e44c
source_content_hash: 037cd2865c67c1db2665fe5ddeb8ac2e5d4f385b3960be9ba8d67256ab9ea4d4
generated_at: '2026-12-26T04:33:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 037cd2865c67c1db2665
source_anchor: While voice descriptions and session prompts can steer an accent, they
  don't
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-26T04:33:28+00:00'
  source_content_hash: 037cd2865c67c1db2665fe5ddeb8ac2e5d4f385b3960be9ba8d67256ab9ea4d4
  reading_scope: full_text
---

# GPT-Live 多语言与地区口音语音代理的提示与语音选择指南

博客介绍如何为跨语言、跨地区的 GPT-Live 语音应用选择和设计声音：先测试内置语音（如印地语 Nira、巴西葡语 Bossa/Tempo、西班牙本土 Senda/Lino），也可用 prompt-to-voice 按文本描述生成合成语音，或由同意录制的说话人创建自定义语音。文中给出印度英语、西班牙中部/北部 Castilian 西语、迪拜 Emirati 阿拉伯语三个示例，并提供会话指令模板，包括语言切换策略、敬语用词示例和语音设计脚本。

**阅读价值：**可直接套用博客中的语音选择流程、prompt-to-voice 描述模板、script_hint 示例和会话指令，为特定地区受众构建更贴近当地口音、数字习惯（如 lakh/crore）和语域的语音代理；并参考发音、编号、混合语言等边界测试清单。

**证据与限制：**语音描述和会话提示只能引导口音，不能保证每条回复都保留该口音，需双向测试语言切换（包括会话重连后）；部分口音描述并非在所有地区通用。基于录音的语音创建需说话人明确同意及相关权利，且不适用于 Zero Data Retention（零数据保留）场景；内置语音目录以官方文档为准。

[原文](https://developers.openai.com/blog/prompting-multilingual-voice-agents)
