---
article_id: fa6ba7f394c1f31878d3
source_content_hash: 7b939f6d5bd4bf4f6b776582bdf1d65f7a4fd2f9540c456cc46593254ccbb3f6
generated_at: '2026-12-19T06:33:55+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7b939f6d5bd4bf4f6b77
source_anchor: Saw weekly Runway Agent tasks rise about 23% with the same number of
  people
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:55+00:00'
  source_content_hash: 7b939f6d5bd4bf4f6b776582bdf1d65f7a4fd2f9540c456cc46593254ccbb3f6
  reading_scope: full_text
---

# Runway 官方案例：用 Claude 作为推理层统一调度 60+ 媒体模型

博客介绍 Runway 将 Claude 作为 Runway Agent 和 Runway Ads 的推理层，由内部 Technical Artists 编写的技能（skills）沉淀创意专家经验，让 Claude 读懂 brief 后从 60 多个媒体模型中为每个镜头选择合适模型和提示方式，并按质量标准生成与重生成。官方报告称，Claude Sonnet 5.5 成为默认推理层后的四周内，每周 Agent 任务数在同等用户规模下上升约 23%，多镜头完整成片的视频会话占比自 7 月起提高约 20%；Runway Ads 默认使用 Claude Opus 5.5，连接 Meta、Google、TikTok 和 LinkedIn 账户，读取投放数据生成新广告变体并测量效果。Runway 用它做自身营销，官方称周广告产出从 77 条增至约 900 条，广告支出回报翻倍、转化率提高 34%、单订阅成本降低 41%。

**阅读价值：**了解如何把推理模型与领域技能文件结合来调度多个生成媒体模型、保持跨工具的一致性，以及将广告投放数据回接到创意生产流程的做法，对构建创意类智能体或自动化广告流水线的团队有参考意义。

**证据与限制：**所有效果数据均为 Runway 官方自报，包括 23% 任务增长、约 20% 成片占比提升、2 倍 ROAS、34% 转化提升、41% 单订阅成本下降及超过 1 亿美元年经常性收入归因，均为企业自报口径，未附独立审计或对照实验细节。Runway Ads 于 9 月进入 beta、10 月正式发布，为当时的发布状态；安全审核由 Runway 自行对每个提示和输出运行，Claude 的拒绝率表现基于 Runway 测试的替代方案比较。

[原文](https://claude.com/customers/runway)
