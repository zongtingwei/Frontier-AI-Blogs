# 乐天借助 Claude Code 加速软件开发

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍乐天将 Claude Code 用于测试、开发、审查、重构和文档，并通过并行会话扩展工程工作量。一个 vLLM 案例在七小时运行及偶尔人工指导下完成特定激活向量提取方法，相对参考方法达到99.9%的数值准确度；团队另自报新功能平均上市时间由24个工作日缩至五天。文章还介绍其借助 Claude Managed Agents，为产品、销售、营销和财务部署专用智能体。

### 用途

为企业改造开发流程提供参考，尤其是并行任务分配、测试辅助开发、代码库上下文指导，以及将多小时任务交给编码助手执行。

### 证据与限制

99.9%指单项实现相对参考方法的数值准确度，不是所有代码修改的正确率；七小时任务仍有偶尔人工指导。效率指标为企业自报，24会话智能体项目当时仍在构建。

[原文](https://claude.com/customers/rakuten)
