# 结合 Claude 与基于性质的测试发现 Python 生态中的缺陷

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-14

研究团队构建 Claude Code 智能体，从代码和文档推导应成立的性质，生成 Hypothesis 测试并通过执行与反思筛选潜在缺陷。首阶段产生 984 份报告，人工选取的 50 份中有 56% 被判为有效缺陷、32% 值得报告；评分筛选后的高分报告分别达到 86% 和 81%。部分缺陷修复已获维护者合并，但也有报告因误解日历语义而被否定。

### 用途

展示将语义推断、自动生成测试、反例搜索和人工复核结合的缺陷发现流程，可为开源项目补充边界条件测试提供参考。

### 证据与限制

人工审查与高分样本经过筛选，比例不能直接外推全部报告；隐含语义可能造成误报，自动修复并非研究重点，示例中模型最初提出的修复也不正确。

[原文](https://www.anthropic.com/research/property-based-testing)
