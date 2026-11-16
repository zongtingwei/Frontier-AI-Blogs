---
article_id: d0a412db452ee32ff11c
source_content_hash: 35c0d77252e4a1b3ecb3cae5cc17fb9b5849fb72bf747df6541d6851dd798c8d
generated_at: '2026-11-16T11:07:00+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 35c0d77252e4a1b3ecb3
source_anchor: up to 300x more efficient than previous methods
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:00+00:00'
  source_content_hash: 35c0d77252e4a1b3ecb3cae5cc17fb9b5849fb72bf747df6541d6851dd798c8d
  reading_scope: full_text
---

# D4RT：四维动态场景重建与追踪的统一模型

Google DeepMind介绍D4RT（Dynamic 4D Reconstruction and Tracking），用统一的编码器-解码器Transformer处理视频，通过查询机制回答“某个像素在任意时间、从指定相机视角位于3D空间何处”，从而以单一框架完成点追踪、点云重建和相机位姿估计。官方技术报告称其比此前方法快18至300倍，在单个TPU上约5秒处理一分钟视频（此前最优方法需约10分钟）。

**阅读价值：**了解用查询式统一架构替代多个专用模型做4D重建的思路，以及其在机器人、AR和世界模型等下游方向的潜在应用。

**证据与限制：**效率与性能数据来自官方报告（arXiv:2512.08924）的自报评测；机器人与AR应用属于博客展望，未给出实际部署验证。

[原文](https://deepmind.google/blog/d4rt-teaching-ai-to-see-the-world-in-four-dimensions)
