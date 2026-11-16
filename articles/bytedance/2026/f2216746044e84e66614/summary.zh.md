---
article_id: f2216746044e84e66614
source_content_hash: b42055f9899faf79c2dca23f6f1232174750d533cbb7d109e2e88410ab274d11
generated_at: '2026-11-16T07:18:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b42055f9899faf79c2dc
source_anchor: generates speech, sound effects, ambience, and other scene-level audio
  elements within one unified framework
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:18:16+00:00'
  source_content_hash: b42055f9899faf79c2dca23f6f1232174750d533cbb7d109e2e88410ab274d11
  reading_scope: full_text
---

# Seed Audio 1.0 音频创作模型发布：以场景为单位的语音、音效与环境声生成

字节跳动 Seed 团队介绍 Seed Audio 1.0，一个统一框架的音频创作模型，可根据提示词在同一场景中生成语音、音效、环境声等元素，并支持对话100毫秒级时间控制、文本描述或授权参考样本塑造音色、单次生成最长两分钟音频。模型支持20多种语言并跨语言保持音色一致，架构上由语言模型组织场景语义、扩散式声学生成器在高保真潜空间输出音频。官方评测显示多数场景可用音频率超90%，多数语言自然度MOS超4.0。

**阅读价值：**适合音视频创作者、游戏与广告制作团队了解场景级音频生成的能力边界：可用于配音对口型、多语言内容本地化、播客与短剧音频制作；也可参考其语言模型加扩散声学的统一架构思路。模型当时通过 BytePlus 提供试用。

**证据与限制：**评测数据来自官方自报的A/B主观评测、人类评估MOS与可用率统计，未提供第三方复现；时间控制目前仅针对角色对话，音效、环境声与音乐的细粒度控制尚未支持；文中为产品介绍，具体质量需实际试用验证。

[原文](https://seed.bytedance.com/en/blog/from-speech-to-audio-creation-introducing-the-seed-audio-1-0-audio-creation-model)
