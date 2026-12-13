# Caylent 基于 Claude Agent SDK 将数据库迁移工期从数月压缩至数天

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

云咨询公司 Caylent 构建了 agentic 交付系统 Caylent Accelerate，用 Claude Agent SDK 编排多个专职 Claude agent（清单解析、方言翻译、守卫验证、摘要生成），通过 Amazon Bedrock 在客户自己的 AWS 账户内运行。博客介绍其将 Arborgold 的 2,500 个存储过程迁移（其中 1,850 个为死代码被识别剔除）从约 2,600 小时压缩至约 220 小时，另有四个迁移项目提速 58% 至 82%，并称 900 多人团队中超过 85% 每天使用 Claude。

### 用途

展示了用 Claude Agent SDK 构建多 agent 流水线做数据库方言翻译与云迁移评估的具体架构：agent 行为用 markdown 定义、按任务选型 Haiku/Sonnet、确定性脚本处理精确任务而 Claude 负责推理判断，可作为企业搭建类似 agentic 系统的参考。

### 证据与限制

数据为 Caylent 官方客户案例自报结果，未经独立验证；工程小时与成本节省为估算值；效果基于其特定迁移场景与 AWS Bedrock 环境条件。

[原文](https://claude.com/customers/caylent)
