---
article_id: ed1489c8631c87b39cf4
source_content_hash: 28711476c56512f3f6d747e5c09118e9031f73e2f8dd71039f5688eeab901a19
generated_at: '2026-12-15T03:53:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 28711476c56512f3f6d7
source_anchor: an attacker could run code without signing in (unauthenticated remote
  code execution, or RCE)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:53:11+00:00'
  source_content_hash: 28711476c56512f3f6d747e5c09118e9031f73e2f8dd71039f5688eeab901a19
  reading_scope: full_text
---

# OpenAI 用 Codex 协调响应严重漏洞

Searchlight Cyber 的 Adam Kues 使用 Codex 和 Daybreak 模型发现 Windows .NET 中的 NemesIIS 漏洞，该漏洞涉及 Microsoft Exchange Server 与 SharePoint Server 共享软件中的一连串逻辑缺陷。OpenAI 用 Codex 分析两个产品的二进制文件，并在自有的受控研究环境中验证：测试的 Exchange 服务器上可实现未经身份验证的远程代码执行（RCE），而测试的 SharePoint 服务器则需要具有添加或编辑站点内容权限的账户。双方联合向 Microsoft 报告并通知 CISA，OpenAI 还用 Codex 设计和测试了补丁发布前的临时防护。

**阅读价值：**展示 AI 在漏洞响应中的应用方式：跨产品追踪漏洞影响范围、区分不同产品的风险等级、在补丁就绪前测试临时防护，可作为安全团队理解协调披露流程和优先级判断的参考。

**证据与限制：**文中测试结果基于 OpenAI 实验室中特定版本和配置的系统，实际环境中受影响情况可能不同；临时防护在实验室设计测试，文中未说明在生产环境的效果；漏洞修复由 Microsoft 开发，博客未给出补丁发布时间或 CVE 编号。

[原文](https://openai.com/index/vulnerability-response-with-ai)
