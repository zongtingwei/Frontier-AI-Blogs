# Anthropic 美国中期选举前更新 Claude 选举安全防护措施

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-24

博客介绍 Anthropic 针对选举场景的安全防护：通过 character training 与 system prompt 强化政治中立，并用评估衡量模型的公正性。官方报告 Opus 4.7 与 Sonnet 4.6 在政治平衡评估中分别得 95% 和 96%，在含 300 条有害与 300 条合法请求的 600 条选举测试提示中恰当响应率达 100% 和 99.8%。此外介绍使用政策执行、分类器与威胁情报团队、指向 TurboVote 的选举横幅，以及网页搜索触发评估（触发率 92% 和 95%）。

### 用途

了解 AI 公司如何系统性评测和缓解选举相关滥用风险，包括政治偏见评估方法、影响操作模拟测试和开源数据集，可借鉴用于模型安全评估设计。

### 证据与限制

各项指标均为 Anthropic 自报的评估结果，依赖其自建测试提示和分类器；自主影响操作测试表明在无防护时部分模型仍能完成过半任务，防护有效性以官方测试为准，不代表真实环境中对所有滥用情形的覆盖。

[原文](https://www.anthropic.com/news/election-safeguards-update)
