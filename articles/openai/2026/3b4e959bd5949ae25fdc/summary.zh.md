---
article_id: 3b4e959bd5949ae25fdc
source_content_hash: d191d15699f93ebaab09b5de902e088ca1070ee76ea1cf57e25b054124d71651
generated_at: '2026-11-13T07:16:12+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 4c72897c3a93f1
source_anchor: The Stateful Runtime Environment is jointly designed to reduce that
  load.
validation: schema, Chinese text, exact source anchor, source version
---

# 介绍 Amazon Bedrock 中面向智能体的有状态运行环境

文章介绍 OpenAI 与 Amazon 联合设计的有状态运行环境，计划在客户 AWS 环境内运行，以 OpenAI 模型支持跨工具、多步骤的智能体工作流。其设计让记忆与历史、工具及流程状态、环境使用和身份权限边界在步骤间延续，减少开发团队自行搭建编排与状态管理的负担；文中列举客户支持、销售、内部 IT 和带审批审计的财务流程，当时产品尚待开放。

**阅读价值：**为规划长期运行的智能体提供架构参考，明确状态持久化、跨工具编排和权限边界等需求，以及运行环境拟承担的基础设施职责。

**证据与限制：**属于产品设计与用途介绍，未给出实现细节、可靠性测试、性能指标或客户部署结果；安全与治理适配是设计目标，不能视为已验证的合规保证。

[原文](https://openai.com/index/introducing-the-stateful-runtime-environment-for-agents-in-amazon-bedrock)
