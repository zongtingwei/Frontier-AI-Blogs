---
article_id: 9e5e9682128d06c87f34
source_content_hash: e244c6f87f86a9a13e955232430c38328998de1d9c2f8680cf17638a23a92c0d
generated_at: '2026-12-14T12:41:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e244c6f87f86a9a13e95
source_anchor: more than 80% of the code we merge into Anthropic's codebase was authored
  by Claude
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:41:12+00:00'
  source_content_hash: e244c6f87f86a9a13e955232430c38328998de1d9c2f8680cf17638a23a92c0d
  reading_scope: full_text
---

# 当 AI 构建自身：Anthropic 论递归自我改进的进展与风险

博客介绍 AI 正在加速 AI 开发本身，并讨论“递归自我改进”的前景与风险。外部证据方面，METR 测得模型可独立完成任务的时长加速翻倍，SWE-bench 与 CORE-Bench 在约两年内从低分到饱和；内部数据显示截至 2026 年 5 月 Anthropic 超过 80% 合并代码由 Claude 编写，工程师人均每日合并代码量达 2024 年的 8 倍，一项 130 人内部调查的中位估计为 4 倍产出。文中还报告模型在训练代码加速任务上从约 3x 提升到约 52x、弱到强监督研究代理恢复 97% 的性能差距、开源任务会话成功率升至 76%，并提出三种未来情景及可验证放缓/暂停的机制设想。

**阅读价值：**提供关于 AI 辅助 AI 研发的公开基准与公司内部数据、图表和方法说明（含脚注中的测量局限），可用于了解递归自我改进的技术趋势、人类角色变化（执行→审查→方向设定）以及全球协调放缓机制的可行性讨论。

**证据与限制：**数据主要来自 Anthropic 自报的内部指标和员工主观估计，代码行数明确被作者承认为不完美且夸大真实效率的衡量；生产力提升自我报告可能偏高（文中引用 METR 研究说明）。外部基准截至文中所报告时间点，未来任务时长推断（如 2027 年可达数周任务）属于趋势外推而非实证结果。研究判断相关评测选自人为挑出的欠佳决策片段（n=129），非对等比较。文中对三种未来情景的讨论为推测性分析，不构成对结果的保证。

[原文](https://www.anthropic.com/institute/recursive-self-improvement)
