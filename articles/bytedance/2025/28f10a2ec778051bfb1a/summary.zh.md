---
article_id: 28f10a2ec778051bfb1a
source_content_hash: 1321b90d780fefd4b65ef971c84768e30eb0a3ed70958010cffe94898ee2902c
generated_at: '2026-12-16T12:54:01+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 1321b90d780fefd4b65e
source_anchor: The pre-training of Seed1.5-VL is divided into three phases
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:00+00:00'
  source_content_hash: 1321b90d780fefd4b65ef971c84768e30eb0a3ed70958010cffe94898ee2902c
  reading_scope: full_text
---

# Seed1.5-VL技术报告：图像、视频、GUI与游戏多模态方案

Seed1.5-VL由532M参数的SeedViT、MLP适配器和20B激活参数的MoE语言模型组成，预训练使用超过3万亿多模态token，并分三阶段扩展对齐、知识和长序列能力，后训练结合SFT、RLHF与RLVR。官方评测称其60个公开基准中38项达到SOTA，19项视频基准中14项、7项GUI任务中3项达到SOTA；训练设施还采用分组视觉token负载均衡和定制数据加载器。

**阅读价值：**可用于参考视觉编码器与MoE语言模型的组合、可切换思考模式的多模态后训练，以及视觉与语言计算不均衡时的并行和数据加载设计。

**证据与限制：**结果来自团队当时公开基准与内部评测，不能等同于独立复测。官方承认其在不规则排列、相似颜色、遮挡下的细粒度感知，华容道、迷宫等高层推理，以及视频动作和事件顺序判断上仍有不足。

[原文](https://seed.bytedance.com/en/blog/first-release-of-seed-vlm-tech-report-comprehensive-solutions-for-image-video-gui-and-game)
