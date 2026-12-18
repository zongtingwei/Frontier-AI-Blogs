---
article_id: 94ee28b93f9d2d830319
source_content_hash: ca10625da9a06bbe8c1e1612cfae28cfd45cfb70a71df53b97f280ff7824bae5
generated_at: '2026-12-18T01:55:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ca10625da9a06bbe8c1e
source_anchor: replay a proposed detection change against seven months of production
  telemetry in under an hour
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:55:46+00:00'
  source_content_hash: ca10625da9a06bbe8c1e1612cfae28cfd45cfb70a71df53b97f280ff7824bae5
  reading_scope: full_text
---

# Block 基于 OpenAI 技术构建 AI 驱动的安全运营

博客介绍 Block（Square、Cash App 与 Afterpay 的母公司）如何在安全团队中使用 OpenAI Defense Factory 及 Daybreak 等 AI 系统处理漏洞发现、检测与响应。检测调优方面，团队可将提议的检测变更在不到一小时内对七个月的生产遥测数据进行回放验证；近期红队演练中，从提交高层级漏洞到自动生成补丁建议仅需约 18 分钟；自动分诊系统每季度交还约 600 小时的误报分诊工作量，并完成约 1,100 分析师小时的告警调查。分诊吞吐量提升 50%，情报收集与调查增加 50%，还新增了自主狩猎能力。文中举例：一次针对单台笔记本的常规告警，经模型在同行评审中关联身份日志，扩展为一场攻击活动的处置；红队演练中模型在约两小时内串联出 SQL 注入、权限提升到横向移动的完整攻击链。所有结果仍由人工验证，团队按任务选择不同模型并保留人工接管与代理互查机制。

**阅读价值：**了解企业安全团队将 AI 用于检测调优、误报分诊、端到端攻击路径推演和补丁建议的具体工作流与量化收益，可参考其按任务选型、人工接管钩子及基准评测的落地做法。

**证据与限制：**数据为 Block 官方报告的自报结果，基于其内部基准与近期红队演练，非第三方评测；企业强调 AI 结果需人工验证，且仅随 AI 判断在实践中的验证程度逐步扩展到更敏感系统。红队两小时攻击链与 18 分钟补丁建议是在演练条件下给出的，性能数字不代表通用环境。

[原文](https://openai.com/index/block-ai-powered-security)
