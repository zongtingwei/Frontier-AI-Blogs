---
article_id: a222c7d64ceb8e8c1e47
source_content_hash: a736c9f3d557481bf0013a8ebe3c4bffdfa3c4d56562af352e06fdb5868d363a
generated_at: '2026-12-13T12:38:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a736c9f3d557481bf001
source_anchor: can be generated on Rocket in roughly 15 minutes for about $200
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:58+00:00'
  source_content_hash: a736c9f3d557481bf0013a8ebe3c4bffdfa3c4d56562af352e06fdb5868d363a
  reading_scope: full_text
---

# Rocket.new 基于 Claude 模型家族从单条提示生成网站

Rocket.new 通过单条自然语言提示生成含表单、导航和设计决策的多页网站。其七层决策架构按任务分流 Claude 模型：Opus 4.6 负责站点架构与用户流的深度研究，Sonnet 4.5 负责生成 HTML/CSS/JavaScript 代码，Haiku 4.5 处理速度和成本敏感的轻量任务。团队称曾通过数百次实验调整系统提示与上下文，使 Sonnet 4.5 在无需迭代的情况下产出动画与媒体丰富的新式设计。

**阅读价值：**展示多模型路由与内部分评工具的工程实践，可参考其如何在不同 Claude 模型间按质量、成本和速度分配任务，以及如何在不更换模型的前提下提升生成式设计质量。

**证据与限制：**为企业自述案例（Anthropic 官方发布），成本与时间对比（约 $200、15 分钟对比传统代理约 $20,000、一个月）及用户数量等数字来自 Rocket 自报，未经独立验证；设计质量评价属主观判断；网站改版功能与 Agent SDK 实验尚处早期阶段。

[原文](https://claude.com/customers/rocket)
