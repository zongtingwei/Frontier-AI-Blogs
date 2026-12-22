# OpenAI 与 Amazon 合作推出 Amazon Bedrock 中的有状态代理运行时环境

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-02-27

博客介绍 OpenAI 与 Amazon 联合推出的运行于 Amazon Bedrock 的 Stateful Runtime Environment，由 OpenAI 模型驱动并针对 AWS 基础设施优化。它针对无状态 API 难以支撑的多步骤生产工作流问题，自动承载工作上下文，包括记忆与历史、工具与工作流状态、环境使用以及身份与权限边界。博客介绍其适用场景包括多系统客服、销售运营、内部 IT 自动化以及带审批和审计的财务流程，并在客户的 AWS 环境内运行以贴合既有安全与治理规则。

### 用途

帮助 AWS 客户了解该运行时如何减少自建代理编排层的负担：状态存储、工具调用、错误处理和长时间任务恢复由运行时承担，团队可专注于业务逻辑；可用于评估多步骤、需审批审计的代理工作流是否迁移到该环境。

### 证据与限制

博客称该运行时在 Amazon Bedrock 中“即将可用”，发布时点尚未上线；内容为产品介绍，未提供定价、性能基准或客户案例数据。

[原文](https://openai.com/index/introducing-the-stateful-runtime-environment-for-agents-in-amazon-bedrock)
