---
article_id: 11ae318b71577c393946
source_content_hash: 72e6d90338bfcd2caec2aa4d4b85aee8400f791e31572578ade36f97998af3c9
generated_at: '2026-11-16T07:27:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 72e6d90338bfcd2caec2
source_anchor: false response rate and false interruption rate have been reduced by
  half
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:27:48+00:00'
  source_content_hash: 72e6d90338bfcd2caec2aa4d4b85aee8400f791e31572578ade36f97998af3c9
  reading_scope: full_text
---

# Seeduplex 全双工语音大模型发布：边听边说与干扰抑制

博客介绍字节跳动 Seed 于 2026 年 4 月 9 日发布的 Seeduplex，一种原生全双工语音大模型，可在“听”的同时“说”。相比上一代半双工架构，该模型持续接收用户音频并联合语音与语义特征判断对话状态，据官方报告在复杂场景下误响应率和误打断率减半，端点延迟降低约 250ms，过早响应率下降 40%，端点 MOS 提升 8%、对话流畅度 MOS 提升 12%。为支撑豆包 App 部署，团队在模型架构、语音数据预训练与多任务后训练、推理性能（投机解码与量化）及高并发稳定性方面做了优化；大规模 A/B 测试显示整体通话满意度提升 8.34 个百分点。

**阅读价值：**了解全双工语音交互相对半双工架构的技术差异与官方评测指标（误响应、打断处理、端点检测、延迟等），可用于语音交互方案设计参考，以及了解从 demo 到大规模部署所需的工程优化项。

**证据与限制：**各项性能数据为官方自报及主观评测结果，对比基准为该司上一代半双工模型与匿名化的业内产品，评测细节未完全公开。据 2026 年 4 月 9 日公告，模型当时已在豆包 App 全量上线，该历史公告不能证明当前仍可用。官方也承认整体对话流畅度与真实人际对话仍有差距。

[原文](https://seed.bytedance.com/en/blog/introducing-seed-full-duplex-speech-llm-attentive-listening-robust-interference-suppression-enabling-more-natural-interaction)
