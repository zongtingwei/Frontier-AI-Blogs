# UST 案例研究：用 Claude 加速芯片验证并嵌入行业平台

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

博客介绍 UST 在自身硬件验证平台上先用 Claude Code（运行 Opus 4.8）读取芯片原理图、生成并运行回归测试，并将实时设备数据与数字孪生对比以提前发现信号完整性问题，官方报告称芯片验证周期缩短 50–70%，标准验证周期从 4 天降到 2 天。UST 还将 Claude 嵌入面向客户的平台：医疗的 UST CarePath、电信的 UST IntelliOps 和银行的 UST FinX，并配套人工审批与审计控制。

### 用途

了解企业级 Claude 部署的具体场景与做法：芯片验证流程改造、行业平台中的人机协作与审批控制设计，可作为类似工程环境引入 AI 的参考。

### 证据与限制

数据来自 UST 与 Anthropic 的客户案例，属企业自报结果，未提供独立验证；效率数字针对其特定验证平台，未必适用于其他环境。

[原文](https://claude.com/customers/ust-case-study)
