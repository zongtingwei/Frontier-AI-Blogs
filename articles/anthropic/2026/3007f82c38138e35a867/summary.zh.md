---
article_id: 3007f82c38138e35a867
source_content_hash: aebafb37e3e482a7f489d8c5967355665c22eb27415b6642a9d17d8e6a024611
generated_at: '2026-12-20T01:20:43+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: aebafb37e3e482a7f489
source_anchor: safety eval asks, “Given a specific input, did the model do the right
  thing?”
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-20T01:20:43+00:00'
  source_content_hash: aebafb37e3e482a7f489d8c5967355665c22eb27415b6642a9d17d8e6a024611
  reading_scope: full_text
---

# 构建高质量 AI 安全评估的方法建议

博客介绍 Anthropic 构建 AI 安全评估的系统性建议，涵盖团队组建（领域与方法专家结合）、沙盒隔离运行、评估设计（区分观察性与因果性问题、确保构念效度、保证结果泛化）、运行（避免数据污染与reward hacking、校准LLM评分器）、预注册分析计划及完整报告统计结果（含置信区间、配置文档、负责任披露缺陷）。文中举例：Claude Fable 5.1 在自杀自伤评估中发现问题后，通过系统提示词修改将 claude.ai 上适当响应率从 API 的 60% 提升至 94%。

**阅读价值：**为构建或依赖安全评估的团队提供可操作清单：如何避免评估被轻易通过或过难、如何用人类标签校准评分器、样本量参考（复杂多轮评估至少100条、简单单轮至少1000条）以及报告不确定性等实践要点。

**证据与限制：**博客介绍的是 Anthropic 自身经验与官方系统卡中的数据（如不同配置下响应率差异可达34个百分点），属于企业自报结果；文中明确说明随着评估科学成熟，这些建议可能演变。

[原文](https://www.anthropic.com/research/building-strong-safety-evaluations)
