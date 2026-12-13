# 为生物领域 AI 智能体铺路：gget virus 确定性检索层提升病毒序列获取可靠性

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-08

博客介绍用 VirBench 基准（120 个病毒序列查询、40 种病原体、人工验证的真实计数）测试 Claude、Biomni OSS、Edison Analysis、GPT 等智能体从 NCBI Virus 检索序列的能力，模型平均准确率为 16.9% 至 91.3%，且同一模型多次运行结果差异很大，影响系统发育树 TMRCA 估计和治疗性抗体表位分析等下游结论。团队与 NCBI 研究者合作开发确定性检索工具 gget virus 后，所有智能体准确率升至 90% 以上，最高达 99.7%，运行间波动基本消除。作者据此主张生物数据库应将智能体视为规模化用户来设计基础设施。

### 用途

帮助读者了解当前 AI 智能体在生物学数据检索中的具体失败模式（漏检、过滤错误、元数据歧义、大结果集中途截断），以及在科学工作流中用确定性工具层替代模型自主导航的思路；对构建科研智能体管线、数据库接口设计有直接参考意义。

### 证据与限制

结论基于 VirBench 基准中 120 个查询的评测和 Ebolavirus 等示例分析，不等于湿实验或临床验证；博客明确指出随着模型能力提升，gget virus 这类工具的收益可能趋近于零，其长期必要性属于作者推测；文中 2026 年疫情数据为博客当时引用的官方报告。

[原文](https://www.anthropic.com/research/agents-in-biology)
