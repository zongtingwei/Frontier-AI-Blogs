---
article_id: 7d3cc50472a3a562d1fa
source_content_hash: 2582cd8eb2053c4e8b5f49c11f22b2e3c4d26828368fd73b9bcd28ee76aa493a
generated_at: '2026-11-16T11:14:17+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 2582cd8eb2053c4e8b5f
source_anchor: The final task was to pick lyrics and melodies that made sense
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:14:17+00:00'
  source_content_hash: 2582cd8eb2053c4e8b5f49c11f22b2e3c4d26828368fd73b9bcd28ee76aa493a
  reading_scope: full_text
---

# Magenta如何支持YACHT与The Flaming Lips的AI音乐创作

博客回顾I/O 2019第二天YACHT和The Flaming Lips如何借助Magenta创作和演出；Magenta当时是基于TensorFlow、探索机器学习辅助创作的开源研究项目。YACHT将旧目录82首歌拆分成人声、贝斯、鼓等声部并切成四小节循环，用模型生成新旋律，也以旧词和启发材料处理歌词，最终由成员筛选、配对、编曲和表演。The Flaming Lips则把88键映射到8个按钮的Piano Genie与水果电容传感结合，演出新歌“Strawberry Orange”，并让观众通过充气水果参与发声。

**阅读价值：**提供两种可复用的人机创作思路：从艺术家既有素材生成候选旋律和歌词，以及用低维控制器和日常物体构造现场交互乐器。

**证据与限制：**这些是个案演出与创作流程，不代表自动生成完整作品的能力；Claire Evans明确指出，生成有开头、中段和结尾的结构化歌曲当时仍力有未逮。

[原文](https://blog.google/innovation-and-ai/products/behind-magenta-tech-rocked-io)
