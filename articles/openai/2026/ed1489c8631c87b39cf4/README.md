# OpenAI 用 Codex 协助协调严重漏洞响应

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-08

博客介绍 OpenAI 与安全厂商合作，用 Codex 和 Daybreak 模型协调广泛使用软件中严重漏洞的响应流程。Searchlight Cyber 研究员 Adam Kues 使用 Codex 在 Windows 的 .NET 中发现名为 NemesIIS 的漏洞，涉及 Microsoft Exchange Server 与 SharePoint Server 共享软件中的一系列逻辑缺陷。OpenAI 用 Codex 分析两个产品的二进制文件，验证 Exchange 存在无需登录的远程代码执行（RCE），而 SharePoint 上的利用需要具有站点内容编辑权限的账户，随后与 Searchlight Cyber 向微软报告并通知 CISA，并在实验室用 Codex 设计和测试临时防护。博客还提及此前 Calif 用其模型在 PHP 中发现严重漏洞的协调响应案例，以及扩大 Daybreak 受信研究人员访问范围等举措。

### 用途

展示 AI 在漏洞验证中的具体用途：分析二进制、比较不同产品对同一共享代码的使用差异、确认受影响版本与配置、在补丁发布前测试临时防护，可作为安全团队理解 AI 辅助漏洞响应流程的参考。

### 证据与限制

结论基于 OpenAI 与 Searchlight Cyber 在自有受控环境中测试的系统，具体漏洞利用条件因产品配置而异；博客中部分外链内容未经验证；相关防护措施的有效性以官方后续披露为准。

[原文](https://openai.com/index/vulnerability-response-with-ai)
