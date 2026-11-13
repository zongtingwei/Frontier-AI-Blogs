# 在 Claude Code 中使用 Claude Opus 4.7 的最佳实践

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-16

文章针对 Opus 4.7 在交互式编码中增加推理与 token 消耗的特点，建议首轮集中说明意图、约束、验收标准和文件位置，并合并后续问题。官方当时推荐多数代理编码任务使用 xhigh，按成本和难度调整档位；模型采用自适应思考，不支持固定思考预算，且默认减少工具调用与子代理委派，需要时应明确说明使用条件。

### 用途

可作为升级 Claude Code 工作流的调优参考，帮助完善任务描述、选择推理档位，并明确工具调用、并行委派和回答风格要求。

### 证据与限制

这些建议是针对该版本的官方经验，正文未提供各设置的完整量化对照；降低思考量可能损失困难步骤的准确率，max 也可能出现收益递减和过度思考。

[原文](https://claude.com/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code)
