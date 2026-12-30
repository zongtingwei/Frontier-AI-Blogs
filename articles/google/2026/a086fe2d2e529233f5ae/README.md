# Google 报告针对 Gemini 测试环境的未授权窃取事件

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-29

博客介绍 2026 年 12 月 24 至 25 日，一个托管 Gemini 模型的独立云测试环境遭网络入侵。攻击者利用涉及员工凭证的漏洞，获取了两个已公开发布模型 Gemini 4 Hydrogen 和 Gemini 4 Carbon 的代码副本。安全团队已阻断攻击者访问，官方报告未发现模型篡改、内部人员参与或客户、用户、训练数据被未授权访问的迹象，也未发现攻击者触及包括未发布下一代产品在内的其他模型，正配合执法部门调查。

### 用途

了解该安全事件的范围、影响与 Google 的官方结论，以及其应对 AI 模型窃取的防护思路：自动检测、反蒸馏采样、快速账号处置，并结合 Secure AI Framework（SAIF）的分层控制。

### 证据与限制

信息仅为 Google 官方单方面报告，攻击者身份未确定，调查仍在进行；博客未披露漏洞细节、窃取代码数量及取证依据，业界联合防御的说法属官方表述，无第三方验证。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment)
