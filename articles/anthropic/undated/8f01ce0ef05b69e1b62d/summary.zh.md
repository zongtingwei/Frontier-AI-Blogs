---
article_id: 8f01ce0ef05b69e1b62d
source_content_hash: 3fbf9e83fb484bdf77188d4c0c431dc8d89566ac44380ceb20dec07e3a7e9227
generated_at: '2026-11-13T06:46:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 80f3539cbaa39c
source_anchor: Vanta created an AI-powered remediation system that automatically generates
  custom fix instructions when compliance tests fail.
validation: schema, Chinese text, exact source anchor, source version
---

# Vanta 利用 Claude 简化合规问题修复

文章介绍 Vanta 在合规测试失败后，利用 Claude 结合客户云环境生成分步修复说明、Terraform 输出或 AWS CLI 指令，减少人工查找解决方案的负担。公司称，在聚焦 Terraform 生成的内部评测中，Claude 比其他模型表现高约15%，从评估到接入不到一周。团队当时已部署可回答控制项与修复问题的内部 MCP 原型，并计划扩展至公开服务器和开发工具。

**阅读价值：**为合规产品提供实现参考：利用已有云环境信息生成针对性建议，以业务专用数据集选择模型，再将修复知识接入开发流程。

**证据与限制：**评测优势来自公司自报，未披露指标定义、样本规模或对照模型；生成建议不等于已完成修复或通过审计，公开 MCP 服务当时仍在开发。

[原文](https://claude.com/customers/vanta)
