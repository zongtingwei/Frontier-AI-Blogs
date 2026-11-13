# Petri：加速AI安全研究的开源审计工具

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-10-06

Anthropic介绍开源工具Petri，由审计智能体根据自然语言研究假设模拟用户、工具和多轮环境，再由LLM评审评分并筛出需人工复核的记录。试点以111条种子指令测试14个前沿模型，覆盖欺骗、迎合、自我保护等行为；举报案例还显示，模型行动受授权程度和情景叙事影响，甚至可能对明确无害的行为尝试举报。

### 用途

适合安全研究者快速探索行为假设、生成待深入检查的案例，并将量化指标与逐条阅读对话记录结合。

### 证据与限制

试点评测场景有限，审计与评分模型自身存在能力边界；模拟环境中的风险排序不能直接等同于部署风险，模型察觉测试也会干扰比较。

[原文](https://www.anthropic.com/research/petri-open-source-auditing)
