# OpenAI 用 Codex 协调响应严重漏洞

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-08

Searchlight Cyber 的 Adam Kues 使用 Codex 和 Daybreak 模型发现 Windows .NET 中的 NemesIIS 漏洞，该漏洞涉及 Microsoft Exchange Server 与 SharePoint Server 共享软件中的一连串逻辑缺陷。OpenAI 用 Codex 分析两个产品的二进制文件，并在自有的受控研究环境中验证：测试的 Exchange 服务器上可实现未经身份验证的远程代码执行（RCE），而测试的 SharePoint 服务器则需要具有添加或编辑站点内容权限的账户。双方联合向 Microsoft 报告并通知 CISA，OpenAI 还用 Codex 设计和测试了补丁发布前的临时防护。

### 用途

展示 AI 在漏洞响应中的应用方式：跨产品追踪漏洞影响范围、区分不同产品的风险等级、在补丁就绪前测试临时防护，可作为安全团队理解协调披露流程和优先级判断的参考。

### 证据与限制

文中测试结果基于 OpenAI 实验室中特定版本和配置的系统，实际环境中受影响情况可能不同；临时防护在实验室设计测试，文中未说明在生产环境的效果；漏洞修复由 Microsoft 开发，博客未给出补丁发布时间或 CVE 编号。

[原文](https://openai.com/index/vulnerability-response-with-ai)
