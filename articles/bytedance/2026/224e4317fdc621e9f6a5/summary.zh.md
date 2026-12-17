---
article_id: 224e4317fdc621e9f6a5
source_content_hash: 728bcd65690692433e6b6280390317fe26f299924519b93befa40ac37d039caa
generated_at: '2026-12-16T12:53:51+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 728bcd65690692433e6b
source_anchor: End-to-end human evaluation shows that, compared with cascaded models,
  SeedRealtime reduces audio-visual conversational pacing issues by half
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:51+00:00'
  source_content_hash: 728bcd65690692433e6b6280390317fe26f299924519b93befa40ac37d039caa
  reading_scope: full_text
---

# SeedRealtime原生视听全双工交互模型

博客发布 SeedRealtime，以统一端到端架构融合音频、视频和文本，让感知、理解、决策与表达在连续视听流上并行运行。官方演示包括多人身份与声线匹配、菜单语境翻译、展品出现时主动提醒、咖啡操作纠错，以及在噪声中判断插话时机并调用工具。端到端人工评测称，相较级联模型，其视听对话节奏问题减少一半，单次对话顺利完整完成的可能性也显著提高。

**阅读价值：**可用于理解不依赖外部 VAD 轮流判定的全双工交互设计，以及联合视觉消歧、持续场景观察和主动响应在导览、教学及实时协助中的应用方式。

**证据与限制：**“减少一半”等指标来自官方人工评测，正文未披露样本量、基线细节或统计区间。七个场景均为官方示例，不能证明复杂多人环境中的普遍可靠性；全面上线是发布时表述。

[原文](https://seed.bytedance.com/en/blog/seedrealtime-audio-visual-full-duplex-llm-released-toward-omni-modal-natural-interaction)
