---
article_id: 306779937977416c22a4
source_content_hash: e67bb4364ceaba399cd020325e2f00c549571b6fba1d87c3617298887ad4703b
generated_at: '2026-12-03T01:52:47+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e67bb4364ceaba399cd0
source_anchor: Your prompts, outputs, agent memory, and session history stay within
  AWS
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:52:46+00:00'
  source_content_hash: e67bb4364ceaba399cd020325e2f00c549571b6fba1d87c3617298887ad4703b
  reading_scope: full_text
---

# Claude Managed Agents for Amazon Bedrock 公测发布介绍

该介绍页宣布 Claude Managed Agents for Amazon Bedrock 进入公开预览。Bedrock 客户可构建自主 agent，由 AWS 运行服务并管理基础设施与数据处理：agent 工具运行在自己 AWS 账户中的 AgentCore Runtime 沙箱，每会话一个容器，可挂载 S3 文件并通过 AgentCore Gateway 调用 MCP 工具，数据留存于 AWS 并支持 IAM、CloudTrail、静态加密。博客介绍适用场景包括代码库现代化、事件管理、实验迭代与审计，并举 Above Security、Ripple、Nomura Research Institute、KnowBe4 等早期客户用例；该服务不额外收费，按现有 Bedrock 定价计费。

**阅读价值：**帮助 AWS 企业用户了解在 Bedrock 治理体系内部署 Claude 长时运行 agent 的方式，判断与 Claude Platform on AWS 两种部署选项的区别，并按文档开始部署。

**证据与限制：**内容为官方产品发布介绍，属公开预览阶段；客户引言为企业自报效果（如模型成本降低 41% 为单一客户自述），无独立评测数据；早期访问客户的成果不代表普遍适用。

[原文](https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock)
