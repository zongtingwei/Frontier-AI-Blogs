---
article_id: 931159437ec9ef5a3472
source_content_hash: 2dba169620af457d691d8a0e17ec1ddf4a549d539332f2dbc4c1a18842b614a6
generated_at: '2026-12-17T05:39:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2dba169620af457d691d
source_anchor: generating human-like audio from just text and 15-seconds of sample
  speech
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:39:53+00:00'
  source_content_hash: 2dba169620af457d691d8a0e17ec1ddf4a549d539332f2dbc4c1a18842b614a6
  reading_scope: full_text
---

# Voice Engine 技术原理与安全研究说明

博客介绍 Voice Engine 的技术原理：基于文本转语音（TTS）模型，仅需一段文本和 15 秒语音样本即可生成类人音频，无需针对特定说话人微调，而是通过扩散过程从随机噪声逐步去噪生成。该模型于 2022 年底开发，2023 年 9 月用于 ChatGPT 语音模式，同年 11 月驱动 TTS API 的六个预设声音，2024 年 3 月向少量可信合作伙伴预览自定义语音功能。博客还说明了安全措施：测试伙伴须遵守禁止未经同意模仿、须获得原说话人明确许可并向听众披露 AI 语音的使用政策，并采用水印和主动监测等技术。

**阅读价值：**了解 Voice Engine 的生成机制（15 秒样本加文本、扩散去噪、无微调）、官方时间线（ChatGPT Voice Mode、TTS API、合作伙伴试点），以及当时的安全约束与部署范围，可用于评估合成语音技术的应用与风险背景。

**证据与限制：**博客明确说明 Voice Engine 当时尚未广泛开放，自定义语音仅向小规模可信伙伴预览；安全措施和水印为当时官方报告，实际效果未提供独立验证；GPT-4o 相关风险与缓解措施仅预告将在后续 system card 中说明。

[原文](https://openai.com/index/expanding-on-how-voice-engine-works-and-our-safety-research)
