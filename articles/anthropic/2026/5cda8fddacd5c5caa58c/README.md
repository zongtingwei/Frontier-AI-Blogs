# 用 Claude 与属性测试在 Python 生态中自动找 bug

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-14

博客介绍一个基于 Claude Code 的 agent，通过阅读类型标注、docstring、函数名和注释推断代码应满足的一般性质，并用 Hypothesis 写属性测试来发现 bug。在 100 多个热门 PyPI 包上运行，984 份报告中人工抽检 50 份，56% 为有效 bug，32% 值得上报；按 15 分制评分排序后，最高分报告中 86% 有效、81% 可上报。已在 NumPy、aws-lambda-powertools、tokenizers 等库报告多个 bug，部分补丁已被合并。

### 用途

可用于了解如何让 LLM 自动生成属性测试来发现开源库逻辑 bug，其五步 agent 流程（读代码、提性质、写测试、自反思、出报告）和降低误报的审核方法可直接借鉴到自己的测试工具链中。

### 证据与限制

56%/32%/86% 等数字基于小规模人工抽检，非全量验证；python-dateutil 案例显示对语义微妙的代码 agent 可能误判性质；作者指出该工作针对一般 bug 而非安全漏洞，自动生成补丁属未来方向。

[原文](https://www.anthropic.com/research/property-based-testing)
