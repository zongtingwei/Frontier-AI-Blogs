---
article_id: b2e8cac498d3c775d996
source_content_hash: c4a061be656b336af0aef54c7495243e86826de0e666d7055908c8598c25b294
generated_at: '2026-11-16T08:43:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c4a061be656b336af0ae
source_anchor: is natively pretrained in an omnimodal manner on massive amounts of
  text
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:29+00:00'
  source_content_hash: c4a061be656b336af0aef54c7495243e86826de0e666d7055908c8598c25b294
  reading_scope: full_text
---

# Qwen3.5-Omni 全模态模型发布：音频与音视频理解、实时交互及 ARIA 语音对齐技术说明

博客介绍 Qwen3.5-Omni 系列（Plus/Flash/Light 三个 Instruct 版本），采用 Thinker-Talker 架构与 Hybrid-Attention MoE，支持 256k 长上下文、超过 10 小时音频和 400 秒 720P 音视频（1 FPS）输入，官方称其预训练使用超过 1 亿小时音视频数据。评测部分称 Qwen3.5-Omni-Plus 在 215 个音频及音视频基准上取得 SOTA，在音频理解、翻译等任务上超过 Gemini-3.1 Pro。实时交互方面支持语义打断、WebSearch、语音控制（音量/语速/情感）与语音克隆，并提出 ARIA（Adaptive Rate Interleave Alignment）动态对齐文本与语音单元，缓解流式语音合成中数字漏读、错读等问题；此外展示音视频结构化描述、字幕生成、歌词时间戳、内容审核与 Audio-Visual Vibe Coding 等用法，并附 Offline/Realtime API 调用示例。

**阅读价值：**可用于了解该系列模型的规格参数、与 Qwen3-Omni 的功能差异、各项评测数据表（含与 Gemini-3.1 Pro、ElevenLabs 等的对比）及语音克隆、多语言语音列表；开发者可参考博客中的 Offline 与 Realtime API 示例代码、推荐视频分辨率/时长配置和结构化描述提示词来评估接入方式。

**证据与限制：**以上为 Qwen 团队官方自报的评测结果与产品介绍，部分对比使用内部测试集（如 Inhouse-Multilingual-avg），竞争产品 API 版本与测试时间为 2026 年 3 月，结果可能随版本变化；OmniGAIA 评测未使用 thinking 提示且以 deepseek-v3.2-thinking 作裁判；Audio-Visual Vibe Coding、语义打断等能力以博客 Demo 展示为准，文中未提供第三方复现验证；ASR/S2TT 支持语言数（113 语言/方言识别、36 语言生成）以官方报告为准。

[原文](https://qwen.ai/blog?id=qwen3.5-omni)
