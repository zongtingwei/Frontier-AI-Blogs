# 利用 Claude 发现并验证关键现实软件中的漏洞

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-27

Anthropic 报告使用未发布的内部研究模型，在初始提示后构建涉及 Chrome、Safari、Android、Windows 和 Linux 的五类攻击链，展示代码执行、数据访问、锁屏绕过及拒绝服务等影响。文章称相关问题已向厂商协调披露并修复，同时总结大规模并行扫描、多样化策略和统一验证流程的经验，建议将安全扫描前移至代码变更阶段。

### 用途

为防御团队评估模型辅助漏洞研究提供案例，并为扫描覆盖、发现验证和开发流程中的安全检查提供参考。

### 证据与限制

结果来自厂商选择性披露的案例及概念验证，未给出整体成功率、计算成本或独立复现统计；不能据此认定公开 Claude 模型具备相同能力。

[原文](https://www.anthropic.com/research/discovering-vulnerabilities-with-claude)
