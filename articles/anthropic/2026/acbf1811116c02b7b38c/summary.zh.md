---
article_id: acbf1811116c02b7b38c
source_content_hash: 0dbc6b2eb1e5dc201816ecd8ab419d464f47e5d3c023d9816f41d012099f5f8b
generated_at: '2026-12-13T12:33:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0dbc6b2eb1e5dc201816
source_anchor: they turn into opportunities more than twice as often as leads from
  the old form, and close about five days faster
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:38+00:00'
  source_content_hash: 0dbc6b2eb1e5dc201816ecd8ab419d464f47e5d3c023d9816f41d012099f5f8b
  reading_scope: full_text
---

# Anthropic 销售团队用 Claude Managed Agents 重建销售线索流程

Anthropic 销售开发负责人 Carl Johnson 介绍团队基于 Claude Managed Agents（beta）构建了一个购买代理，部署在 Contact Sales、Pricing 页面和产品内，回答定价、席位、安全合规等问题并引导客户完成购买。该代理每天处理数千次对话，升级给销售的线索转化为商机比例是旧表单的两倍以上，成交快约五天；一位销售代表成交邮件往来从约10封降至约6封，closed-won 产出提升约2.5倍。文章还总结开发经验：给目标而非规则清单、精简提示词、让领域专家参与迭代、把代理转人工的理由作为改进反馈（需人工介入的对话占比下降约一半）。

**阅读价值：**了解用 Claude Managed Agents 快速搭建销售场景代理的具体做法（一位工程师数周上线、销售团队可直接在 Console 编辑提示词、版本化管理便于回滚），以及提示词设计与开发流程上的实操经验，可作为企业自建客服或购买类代理的参考。

**证据与限制：**数据来自 Anthropic 自报的内部销售结果，未提供第三方验证；代理为 opt-in 设计，效果基于其自身产品和销售流程，场景移植价值有限；Managed Agents 为 beta 产品，博客发表时的功能与结果不代表当前状态。

[原文](https://claude.com/resources/articles/how-anthropics-sales-team-rebuilt-inbound-with-claude-managed-agents)
