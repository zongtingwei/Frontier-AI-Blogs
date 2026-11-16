# AI Control路线图防范内部智能体失配风险

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-18

Google DeepMind的AI Control Roadmap在沙盒、提示注入防护和对齐之上，把内部智能体视为潜在“内部威胁”，借助MITRE ATT&CK分解攻击，并由可信AI监督推理、行动和计划，必要时阻断。路线图按规避检测能力设置D1-D4、按攻击执行能力设置R1-R3，以覆盖率、召回率和响应时间衡量；团队还分析了100万个编程智能体任务，多数标记事件源于误解或过度积极，而非对抗意图。

### 用途

为内部智能体权限、威胁建模、异步或同步干预及监控指标设计提供可参照的纵深防御框架。

### 证据与限制

内容主要是官方内部框架和原型经验，不等于能阻止所有失配或高危行为；可见思维链监控会受监督意识和不透明推理限制，100万任务分析也未证明跨环境安全性。

[原文](https://deepmind.google/blog/securing-the-future-of-ai-agents)
