---
article_id: 50bd4ddf12f9e1570ecf
source_content_hash: a3cf17afd8144f3fa25fef0e6319dc96fc47035945926e3080beef901e3c3cf3
generated_at: '2026-11-16T08:43:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a3cf17afd8144f3fa25f
source_anchor: 'The entire Qwen3-TTS multi-codebook model series is now open-sourced,
  featuring two sizes: 1.7B and 0.6B.'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:51+00:00'
  source_content_hash: a3cf17afd8144f3fa25fef0e6319dc96fc47035945926e3080beef901e3c3cf3
  reading_scope: full_text
---

# Qwen3-TTS 系列开源：音色设计、克隆与语音生成

博客宣布 Qwen3-TTS 多码本语音生成模型系列开源，包含 1.7B 和 0.6B 两种规模，覆盖 VoiceDesign、CustomVoice 和 Base 三类模型，支持音色克隆（3秒参考音频）、自然语言音色设计、风格指令控制及流式生成。架构基于自研 Qwen3-TTS-Tokenizer-12Hz 编码器与轻量非 DiT 端到端设计，首包延迟最低 97ms，支持中英日韩等 10 种语言及方言。官方评测称语音克隆在 Seed-tts-eval 十语种平均 WER 1.835%、说话人相似度 0.789，超过 MiniMax 和 ElevenLabs 等对比模型。

**阅读价值：**开发者可据此了解各模型的适用场景：VoiceDesign 用于按文字描述创建音色，CustomVoice 提供 9 种预设音色的风格与跨语言控制，Base 用于快速克隆和微调；也可参考其评测指标选择模型规模或在实时交互、长文本朗读等场景应用。

**证据与限制：**性能数据均为 Qwen 官方自报评测结果（InstructTTS-Eval、Seed-tts-eval、LibriSpeech 等），第三方独立验证情况未在博客中说明；文中的延迟、WER 等数字依赖其测试条件，实际效果因场景而异；博客含示例音频与表格链接，本文本未包含音频样本本身。

[原文](https://qwen.ai/blog?id=qwen3tts-0115)
