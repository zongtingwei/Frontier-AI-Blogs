---
article_id: 6f42239c080ae4968575
source_content_hash: 747a63a0f3c3bce5c786196276fd36fbe7dca9873e303545c81bfe69d0151d3c
generated_at: '2026-12-17T05:39:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 747a63a0f3c3bce5c786
source_anchor: Curative built a hierarchy of agents on Claude to sign provider contracts
  about 50 times faster
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:39:05+00:00'
  source_content_hash: 747a63a0f3c3bce5c786196276fd36fbe7dca9873e303545c81bfe69d0151d3c
  reading_scope: full_text
---

# Curative 用 Claude 智能体 Gwen 构建全国医疗服务提供者签约网络

博客介绍 Curative（2020年成立，2022年推出健康计划）基于 Claude 构建分层智能体体系，核心是 negotiating provider 合同的智能体 Gwen，主要运行在 Claude Opus 上，辅以 Sonnet 费率审核员和 Haiku 输出检查员，非标准费率升级给人工审批。官方报告称 Gwen 每周签约 2,000 至 2,400 份合同，累计超 23,000 份，速度约为其 2025 年人工团队的 50 倍，单份合同约耗 2000 万 token；合同签订最快约一小时，理赔争议回复从约 90 天缩短到 30 分钟内。

**阅读价值：**可了解用智能体与人协作谈判商业合同的落地架构与经验：单一通用工具（Python）、按对方习惯渠道沟通（传真使成功率翻倍）、每次运行隔离、在 PHI 环境外先实验、用 Claude Code 抽样历史运行持续改进，以及通过审核员而非单纯提高智能体权限来控风险。

**证据与限制：**所有数据（50 倍速度、23,000 份合同、2.5 倍人效等）来自企业自报或内部估计，未经独立验证；Gwen 于 2026 年 3 月至 10 月上线，属于当时阶段成果；智能体处理 PHI 时依赖后端控制与审计日志，博客未提供合规细节；文中数据与展望（护理导航智能体等）为官方计划陈述，不代表产品现状。

[原文](https://claude.com/resources/articles/how-curative-is-building-a-national-provider-network-with-agents-on-claude)
