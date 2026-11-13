# Qonto 如何借助 Amazon Bedrock 上的 Claude 代办小企业财务事务

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Qonto 当时通过 Amazon Bedrock 接入 Claude，按任务复杂度选择模型，让操作型智能体准备转账、工资付款和发票，让分析型智能体回答交易与现金流问题。案例自报转账、发票创建和工资流程分别实现 2 倍、3 倍与 5 倍提速；涉及财务或客户关系影响的操作要求用户确认，最敏感场景还结合确定性检查，保留最终决策权。

### 用途

提供金融智能体中任务分工、模型路由、批量处理与人工确认相结合的设计参考。

### 证据与限制

提速数字和大额转账案例来自企业陈述，未披露对照方法或错误率；供应商层面的合规描述不等于全面合规验证，对账和主动提醒仍属规划。

[原文](https://claude.com/customers/qonto)
