# Rocket Money 如何借助 Claude 构建个人财务智能体

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Rocket Money 的短信财务助手 Rowan：请求先经分类器路由至单一职责子智能体，常规操作则固化为确定性代码，网站变化导致流程失效时再由智能体修复。系统通过结构化输出、执行结果分类和调用追踪支持评测与排错。团队报告测试期几乎未见幻觉、月度代码提交量约增至11倍；文章发布时产品正开始分阶段私密推出。

### 用途

为需要可靠执行的智能体提供架构参考：缩小单次任务范围、结合代码与模型、检查行动是否完成，并将错误定位到具体分类器或调用。

### 证据与限制

近零幻觉是团队对测试期的观察，未披露样本量或独立评测，不能视为财务操作百分之百正确的保证；提交量增长也不能直接等同于代码质量或生产率同比例提升。

[原文](https://claude.com/customers/rocket-money)
