---
article_id: f01d7636e387314c619d
source_content_hash: ad3c22f5dddf702d7025541ca6f7e19dbc5c1a4b82e33999466686792b8f8d53
generated_at: '2026-12-16T12:53:27+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: ad3c22f5dddf702d7025
source_anchor: BAGEL is a Unified Multimodal Model for both understanding and generation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:27+00:00'
  source_content_hash: ad3c22f5dddf702d7025541ca6f7e19dbc5c1a4b82e33999466686792b8f8d53
  reading_scope: full_text
---

# BAGEL：开源统一多模态理解与生成模型

博客介绍 Seed 团队开源的 BAGEL：总参数14B、激活参数7B，采用MoT架构，以交错文本、图像、视频和网页数据预训练，统一支持理解、生成、编辑、风格迁移与导航。团队将能力涌现概括为约1.5T tokens出现基础生成、2.5T至3.5T tokens出现传统编辑、3.5T tokens后集中出现复杂控制与推理；官方报告GenEval总分88%，加入CoT后IntelligentBench由44.9升至55.3。博客当时称权重、代码和演示平台已开放。

**阅读价值：**适合研究统一多模态模型的MoT架构、交错数据扩展、CoT对推理型生成与编辑的作用，并可参考其分阶段能力观察和基准组合。

**证据与限制：**榜单分数和“涌现”阶段均来自团队实验，其中复杂智能编辑仍缺乏成熟评测策略，部分结论依赖团队新设基准；比较只覆盖文中所列模型与设置，不能外推为全面领先或证明数据扩展与能力提升的普遍因果关系。

[原文](https://seed.bytedance.com/en/blog/seed-research-bagel-the-open-source-unified-multimodal-model-an-all-in-one-model)
