# Claude Code 中的模型选择与 effort 级别说明

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-07

官方文章解释 Claude Code 两个设置的区别：模型选择决定使用哪一组训练后冻结的权重及每 token 成本；effort 级别则是随请求发送给模型的输入，控制 Claude 读取文件数量、验证程度和多步任务推进的深度，而不只是思考时间。文章给出选择建议：多数任务用模型默认 effort，常规任务用小模型，困难或模糊任务用大模型；出错时先检查上下文，再判断是模型能力不足（换大模型）还是投入不够（调高 effort）。文中提到 Opus 4.8 在默认 effort 下以相近 token 数产出更好结果，Fable 在长多步任务上完成其他模型无法企及的工作但每 token 成本最高。

### 用途

帮助 Claude Code 用户理解 tokenization、权重与推理机制，以及如何按任务类型和失败原因选择模型与 effort 级别，从而在速度、成本和质量间取舍。

### 证据与限制

模型能力、成本对比与 Opus 4.8、Fable 的表现均来自博客作者的内部测试和官方报告，属经验性指导而非保证；博客发布时的产品信息，不代表当前状态。effort 级别不硬性限制 token 消耗，硬上限只有 max_tokens。

[原文](https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code)
