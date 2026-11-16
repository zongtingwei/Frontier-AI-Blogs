---
article_id: 224e4317fdc621e9f6a5
source_content_hash: 243d35372e679dc14eda67a11d1af780bd87a53985dc957d78bc55527341f5df
generated_at: '2026-11-16T07:18:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 243d35372e679dc14eda
source_anchor: compared with cascaded models, SeedRealtime reduces audio-visual conversational
  pacing issues by half
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:18:21+00:00'
  source_content_hash: 243d35372e679dc14eda67a11d1af780bd87a53985dc957d78bc55527341f5df
  reading_scope: full_text
---

# SeedRealtime 音视全双工大模型发布：面向全模态自然交互

博客介绍字节跳动 Seed 于 2026-08-05 发布的 SeedRealtime，一个原生音视全双工 LLM。该模型用统一架构融合音频、视频与文本，支持三项能力：联合音视理解（借助视觉消解同音歧义、理解时间指代）、主动交互（持续感知场景变化并自主提醒、穿插工具调用）、自然对话节奏（不依赖外部 VAD 自主决定插话时机并抗干扰）。官方报告端到端人工评测显示，相比级联模型，音视对话节奏问题减少一半，单次对话顺利完成的可能性显著提升。

**阅读价值：**了解音视全双工交互的技术路线与真实场景示例：多人聚餐时识别人脸与声线、博物馆中按视觉目标主动提醒、嘈杂机场中区分无关闲聊并保留关键信息等，可用于设计实时多模态助手或评估全双工对话系统的交互节奏与抗干扰策略。

**证据与限制：**性能数据来自官方端到端人工评测，属厂商自报结果，未提供第三方基准或对比细节；文中能力以七个示例场景演示，未说明在极端噪声、多人重叠说话等条件下的失败率与适用范围；未来方向（更低延迟、工具执行等）为规划，不代表已实现。

[原文](https://seed.bytedance.com/en/blog/seedrealtime-audio-visual-full-duplex-llm-released-toward-omni-modal-natural-interaction)
