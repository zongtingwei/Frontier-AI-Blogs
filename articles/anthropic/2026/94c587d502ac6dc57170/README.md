# Anthropic 网络安全指南：AI 过渡期给防御者的六步防护建议

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-11

Anthropic 网络安全负责人 Michael Moore 介绍 AI 如何同时加速攻击与防御，并认为长期来看 AI 更有利于防御方。博客给出六项当前可执行措施：收缩互联网暴露面、24 小时内修补对外系统漏洞、启用抗钓鱼认证（passkey/硬件密钥）、削减应用与密钥的常驻权限、全面部署 EDR 并预先授权响应流程、集中保存日志并让 AI 代理只读分析。文中引用 Claude Mythos Preview 在预发布测试中利用主流操作系统和浏览器零日漏洞、Firefox 补丁 18 个中 8 个被复现利用、Drupal 漏洞补丁约一天后即遭野外利用等案例，以及 Verizon DBIR 中漏洞利用占入侵途径 31% 的数据。

### 用途

安全团队可直接按六个步骤对照自查：用公网扫描索引比对资产清单、为管理员启用 passkey、清理第三方应用权限、补齐 EDR 覆盖并预先指定可断网/禁账户的负责人、为 AI 代理开设只读日志访问权限。文中的补丁时限（关键漏洞 24 小时）和日志保存策略可作为制定内部安全基线的参考。

### 证据与限制

文中多项数据来自 Anthropic 自家模型测试（如 Firefox 利用率为已知已修补漏洞、脱离完整浏览器防御环境测得）、合作伙伴自报结果（如 eSentire 的 12 万次调查）及厂商报告，为官方或第三方自报口径；“AI 长期有利于防御”是博客的预测观点而非已验证结论；具体时效性建议以各来源原始发布为准。

[原文](https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition)
