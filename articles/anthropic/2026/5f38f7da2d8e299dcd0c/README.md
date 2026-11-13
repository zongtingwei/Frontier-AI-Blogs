# 用 Claude 自动设计评测并开展爬山式优化

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-28

文章介绍 claude-api 技能中的 build-eval 与 hillclimb 命令：先构建贴近生产任务、经人工校准的评测，再逐轮修改提示、技能或模型配置，并用留出集检查过拟合。流程强调评分器一致性、环境隔离、置信区间和噪声控制，退步时撤销修改。官方内部客服基准含44张工单，最终配置在14张留出工单上的准确率由78.6%升至90.5%，成本约为原来的五分之一。

### 用途

提供从样本采集、评分器校准到可回退优化的具体流程，适合建立既关注质量也关注成本的智能体评测。

### 证据与限制

示例属于内部小规模基准，不能直接代表生产收益；多轮依据留出集选择配置仍需警惕选择偏差，且修改任务或评分器后的分数变化不全是能力提升。

[原文](https://claude.dev/blog/automating-eval-design-and-hillclimbing)
