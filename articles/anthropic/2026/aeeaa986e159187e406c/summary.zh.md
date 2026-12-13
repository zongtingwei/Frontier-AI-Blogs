---
article_id: aeeaa986e159187e406c
source_content_hash: 6bd7c8b0c2edbd8d373d1c16b49b62a9f924d3cd3567ab9aa821b8e7ed56cd5c
generated_at: '2026-12-13T12:34:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6bd7c8b0c2edbd8d373d
source_anchor: 50+ agents built with Managed Agents in production
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:19+00:00'
  source_content_hash: 6bd7c8b0c2edbd8d373d1c16b49b62a9f924d3cd3567ab9aa821b8e7ed56cd5c
  reading_scope: full_text
---

# ABC Legal 用 Claude Managed Agents 让全员构建 AI 代理的实践

美国法律文书送达公司 ABC Legal 的 CTO Brandon Fuller 向约1,100名员工部署 Claude Enterprise 后，又引入 Claude Managed Agents，将代理定义为 git 仓库中的配置与提示词代码，通过 pull request 部署、审查和回滚。公司用 Claude Code 培训了15名非开发人员的指导委员会成员，一周内全部建成可用代理，一个月内约50多个代理上线。截至2026年7月，公司报告50多个代理投入生产，覆盖文书送达、eFiling 拒件诊断、律师排期、财务 AR 对账等环节，相关人工任务成本降低约50%，约310名员工日常使用 Claude。

**阅读价值：**展示了企业级代理舰队的管理方法：一切皆代码、以 PR 为控制面、先人工审核后自动化、harvester-tuner 反馈循环，以及按价值成本比衡量每个代理，可直接借鉴于非开发团队搭建生产级自动化流程。

**证据与限制：**数据为 ABC Legal 官方自报的效率与成本结果，未经独立审计，效果依赖其业务结构和早期部署经验；Claude Managed Agents 当时仍处早期阶段，具体功能与定价可能随平台演进变化。

[原文](https://claude.com/resources/articles/how-abc-legal-turned-every-employee-into-a-builder-with-claude-managed-agents)
