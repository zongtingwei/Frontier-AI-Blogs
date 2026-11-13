---
article_id: 9c2e899d121755363e2a
source_content_hash: fdcc362f9baa7f343dfa1137da27268954e172081bb9bf0a08715dbb86398bb0
generated_at: '2026-11-13T06:20:06+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: bbf2a3405ed436
source_anchor: Claude Security checks open findings against the code that changed
  and marks them fixed when the fix lands
validation: schema, Chinese text, exact source anchor, source version
---

# Claude Security 新增持续扫描与修复跟踪

文章介绍当时面向 Claude Enterprise 公测的 Claude Security 更新：先建立深度扫描基线，再按代码变更的风险与复杂度定期扫描，并在修复落地后关闭发现、问题复现时重新打开。多仓库项目、团队知识库和可编辑威胁模型用于结合部署环境判断风险，每项发现附严重程度与攻击可达路径说明。API、Webhooks、MCP 和角色权限控制则支持把发现处理接入现有工程流程。

**阅读价值：**为安全团队评估持续漏洞管理提供具体检查项，包括跨服务分析、环境上下文、修复状态核验，以及与开发工具和权限体系的集成。

**证据与限制：**发现漏洞数量和客户评价均为官方披露，未给出误报率、漏报率或独立验证结果；自动标记修复不等于完整安全保证，公测范围及优惠仅适用于文中所述时期与条件。

[原文](https://claude.com/resources/articles/claude-security-now-scans-continuously-and-tracks-fixes)
