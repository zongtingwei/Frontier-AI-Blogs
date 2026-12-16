---
article_id: ed1489c8631c87b39cf4
source_content_hash: 357ab238bd1c8942271b028d51ef4432354a676e47ab64c8733bcbdedc6dad29
generated_at: '2026-12-16T03:45:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 357ab238bd1c8942271b
source_anchor: an attacker could run code without signing in (unauthenticated remote
  code execution, or RCE)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:32+00:00'
  source_content_hash: 357ab238bd1c8942271b028d51ef4432354a676e47ab64c8733bcbdedc6dad29
  reading_scope: full_text
---

# OpenAI 博客介绍用 Codex 协调应对严重软件漏洞

博客介绍 OpenAI 用 Codex 和 Daybreak 模型协调漏洞披露流程：与研究人员、开发者和安全厂商一起跨产品追踪漏洞、确认影响范围并在补丁发布前测试临时防护。案例包括 Searchlight Cyber 的 Adam Kues 用 Codex 发现 .NET 上的 NemesIIS 漏洞链，影响 Microsoft Exchange Server 和 SharePoint Server；测试显示 Exchange 上可实现未认证远程代码执行（RCE），SharePoint 上则需要具内容编辑权限的账户。研究结论已联合报告微软并通知 CISA，微软开发了补丁。

**阅读价值：**帮助安全团队理解 AI 如何加速漏洞分析、影响范围确认和临时防护设计；对同时运维 Exchange 和 SharePoint 的团队说明了两者受影响条件不同，可据此排定修复优先级。

**证据与限制：**结果基于 OpenAI 与合作方在自有受控研究环境中对特定版本系统的测试，官方报告称不必然适用于所有配置；补丁由微软开发，临时防护是在实验室设计测试，效果未经大规模生产环境验证。

[原文](https://openai.com/index/vulnerability-response-with-ai)
