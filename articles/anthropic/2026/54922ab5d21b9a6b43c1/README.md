# 如何选择 Claude Code 的模型与 effort 等级

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-07

文章区分 Claude Code 的模型选择与 effort：前者决定处理请求的固定权重和能力范围，后者影响推理、读文件、调用工具及验证等整体投入。作者建议通常使用默认 effort，常规任务选择较小模型，复杂或模糊任务选择更强模型；失败时先检查上下文，再判断是能力不足还是遗漏必要步骤。文章还指出 effort 会影响 token 消耗，但并不是硬性用量上限。

### 用途

提供可操作的排错与成本优化思路：缺少背景先补上下文，跳过检查可提高 effort，充分尝试仍失败则考虑更强模型。

### 证据与限制

属于官方使用指南，模型间质量和成本结论依赖任务及内部测试；文中未提供完整评测方法，不能保证提高 effort 或更换模型必然改善结果。

[原文](https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code)
