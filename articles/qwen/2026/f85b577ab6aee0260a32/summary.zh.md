---
article_id: f85b577ab6aee0260a32
source_content_hash: 94bd34fccdbc99d2b870746f9a73de46468a52a7f43e170372850fa3c92874bd
generated_at: '2026-11-16T07:17:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 94bd34fccdbc99d2b870
source_anchor: average lagging (LAAL) drops from 2.8 seconds to 2.3 seconds
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:17:45+00:00'
  source_content_hash: 94bd34fccdbc99d2b870746f9a73de46468a52a7f43e170372850fa3c92874bd
  reading_scope: full_text
---

# Qwen3.8-LiveTranslate：实时同传模型，新增说话人分离与双语同步输出

博客介绍 Qwen3.8-LiveTranslate，采用基于 Hybrid-MoE 的 Thinker–Talker 两模块设计与 Interleave 架构，将音频与文本交织为单一序列进行端到端同声传译。官方报告平均延迟（LAAL）从上一代的 2.8 秒降至 2.3 秒，支持 60 种语言的音频输入与文本输出、29 种语言的语音输出，新增实时说话人分离、源语言与译文同屏输出、基于长上下文的指代与术语消歧三项能力。评测显示其在 14 个语言方向的多说话人长音频集 Omnilingua-MSpeaker 和 70 个语言方向的 FLEURS 测试集上优于上一代及主流实时同传系统。

**阅读价值：**可了解该模型同传架构（音频-文本交织流与缓存复用）及三大新功能；文末提供完整 DashScope WebSocket 客户端示例代码，覆盖麦克风采集、会话配置（说话人分离、热词、图像帧上下文）、音频回放与会话关闭全流程，可直接用于搭建实时翻译应用。

**证据与限制：**性能数据（LAAL、FLEURS、Omnilingua-MSpeaker 四维度对比）为官方在特定测试集上的自报评测结果，未附第三方独立验证；说话人分离与音色保持的实际效果依赖具体场景；博客提到的跨会话记忆等仅为未来方向，非已发布功能。

[原文](https://qwen.ai/blog?id=qwen3.8-livetranslate)
