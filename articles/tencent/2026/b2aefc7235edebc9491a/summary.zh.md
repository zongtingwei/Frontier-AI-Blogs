---
article_id: b2aefc7235edebc9491a
source_content_hash: a379ca0fb2c09c2d8b4d3b5d2e67f316b45fde546ae33c52da67b659422a2cb5
generated_at: '2026-11-18T03:09:39+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: a379ca0fb2c09c2d8b4d
source_anchor: featuring 224B total parameters (including 64B Engram parameters) with
  just 12B active parameters per token
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-18T03:09:39+00:00'
  source_content_hash: a379ca0fb2c09c2d8b4d3b5d2e67f316b45fde546ae33c52da67b659422a2cb5
  reading_scope: full_text
---

# 腾讯Hy4 flash面向日常办公的成本与性能优化

博客介绍Hy4 flash拥有224B总参数（含64B Engram）、每token激活12B，支持原生多模态和1M上下文；每百万token的缓存输入、输入、输出API价分别为0.003、0.070、0.281美元。其通过混合注意力、LatentMoE、Engram、自蒸馏、强化学习、megakernels、4位量化及DFly降本提速，官方称平均输出token减半、解码超过150 token/s。官方称总体任务表现略高于Hy4 preview，WorkIndex单任务成本为其1/13、Hy4的1/20及指定DeepSeek模型的1/8；85名内部用户对259项、27类任务盲测时，满意度接近Claude Haiku 5.5且端到端完成时间最短。

**阅读价值：**官方推荐用于深度搜索、文档处理、幻灯片制作、简单前端演示和电脑操作等日常任务，复杂长程软件工程仍推荐Hy4；WorkIndex及公开智能体基准、合作方场景数据可用于核对质量、时延、token与任务成本的权衡。

**证据与限制：**WorkIndex是内部基准，效率及WorkBuddy、元宝、微信支付、企业微信等结果均为企业自报，盲测规模和场景有限，不能外推为普遍优势；DeepSeek成本对照采用Max档高峰价。当时免费及五折促销截至11月30日，OpenRouter上线和开放权重分别属于即将推出及未来计划。

[原文](https://hunyuan.tencent.com/hy4-flash)
