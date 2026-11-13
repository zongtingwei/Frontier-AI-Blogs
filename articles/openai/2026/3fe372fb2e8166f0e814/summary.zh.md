---
article_id: 3fe372fb2e8166f0e814
source_content_hash: 87dfcd9aedc0dc12829666b87c7eee54e44c4f6b3d91e47c36bd09deff871313
generated_at: '2026-11-13T06:20:06+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: bbf2a3405ed436
source_anchor: Cloudflare runs automated checks on these proposals, and its team reviews
  them before sharing them with customers.
validation: schema, Chinese text, exact source anchor, source version
---

# Cloudflare 借助 OpenAI 将漏洞发现与防御衔接

文章介绍 Cloudflare 的早期访问安全服务：用 Daybreak 模型调查客户授权代码，再结合实时流量、安全信号和验证结果排序风险，提出代码补丁或定制 WAF 规则。方案经过自动检查及团队审核后交由客户决定是否实施，将源码问题与生产环境中的实际暴露联系起来。文中另以 Codex 工程案例说明效率收益，Cloudflare 自述四名开发者用三天重建产品、花费1100美元令牌费用，而更多人力需求属于负责人估算。

**阅读价值：**展示如何把代码级漏洞分析、生产可达性、临时防护和人工审批连接成工作流，可供安全运营与 AI 辅助开发流程设计参考。

**证据与限制：**安全服务处于早期访问阶段，未提供独立的检出率或攻击减少数据；工程效率来自单个客户案例和反事实估算，令牌费用不代表项目总成本，网络整体拦截量也不能归因于 Daybreak。

[原文](https://openai.com/index/cloudflare-cyber)
