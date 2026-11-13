# Semgrep 如何通过 Amazon Bedrock 中的 Claude 提供 AI 代码安全功能

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Semgrep 将确定性代码扫描与 Claude 的上下文分析结合，通过 Amazon Bedrock 支持误报过滤、修复建议和组件分类，并按任务评测选择模型。公司报告，20%的安全发现被标为可忽略，用户与安全研究人员的认同率分别为92%和96%；两项内部评测中，Claude 相对此前使用的 GPT-4o 分别提升16%和17%。文章还介绍了让助手调用扫描器检查生成代码的开源 MCP 工具。

### 用途

为应用安全团队提供组合静态分析与语言模型的参考：使用预分类告警建立任务评测，纳入项目上下文，并实测思考预算对误报判断的影响。

### 证据与限制

提升幅度来自企业内部评测，文中未完整披露指标定义、样本构成或统计不确定性；认同率不等于安全保证，功能组合也并非全部由 Claude 单独驱动。

[原文](https://claude.com/customers/semgrep)
