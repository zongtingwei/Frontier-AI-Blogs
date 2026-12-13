# AI加速攻防背景下的安全防护计划准备建议

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-10

博客介绍Anthropic安全团队基于Project Glasswing实践提出的七项防护建议：用CISA KEV目录和EPSS优先级缩短补丁窗口、为漏洞报告量级增长做准备、在CI中加入静态分析与AI辅助代码审查、主动扫描自有代码库中的存量漏洞、采用零信任与硬件绑定凭证等“假设已失陷”设计、维护暴露面清单并用AI做外部红队测试、缩短事件响应时间。博客还给出向开源维护者提交漏洞报告的质量标准，以及无安全团队的小型组织的简化行动清单。

### 用途

安全团队可直接按七项建议逐项对照自查，博客附有KEV、EPSS、SLSA、OpenSSF Scorecard、MITRE ATT&CK等参考框架表，适合用于制定补丁优先级流程、AI漏洞扫描试点和应急变更授权流程。

### 证据与限制

博客对“24个月内漏洞发现量将大幅增加”属官方预测而非实测数据；文中AI辅助场景（如自动分诊、补丁生成、自主红队）的描述基于Anthropic自身观察，未附具体量化效果数据，采用时需自行验证；模型名称Claude Mythos Preview为当时发布信息。

[原文](https://claude.com/resources/articles/preparing-your-security-program-for-ai-accelerated-offense)
