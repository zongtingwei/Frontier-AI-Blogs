# "think"工具：让 Claude 在复杂工具调用中停下来思考

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-03-20

博客介绍 Anthropic 为 Claude 提供的 "think" 工具，即在响应生成过程中插入一个专门的思考步骤，用于在长链工具调用、策略密集环境中检查信息是否齐全。在 τ-bench 航空领域，"think" 工具配合优化提示词取得 pass^1 0.570，对比基线 0.370（相对提升 54%）；零售领域为 0.812 对 0.783。SWE-bench 实验中该工具平均带来 1.6% 提升（Welch's t 检验 p < .001）。博客当时建议大多数场景优先使用扩展思考（extended thinking）功能。

### 用途

开发者可据此了解 "think" 工具的适用场景（工具输出分析、策略合规、顺序决策）与不适用场景（非顺序调用、简单指令跟随），以及把复杂指令放进系统提示词并配领域示例等实现实践。

### 证据与限制

数据来自 τ-bench 与 SWE-bench 评测及官方自报实验结果，适用范围限于复杂顺序工具调用；SWE-bench 实验样本量不对称（n=30 与 n=144）；结论基于 Claude 3.7 Sonnet，且博客已建议多数情况改用扩展思考。

[原文](https://www.anthropic.com/research/claude-think-tool)
