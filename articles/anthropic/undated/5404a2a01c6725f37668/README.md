# CircleCI 如何借助 Claude 构建代码验证智能体

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 CircleCI 使用 Claude Agent SDK 构建 Chunk，让智能体读取构建日志和历史测试结果，在按客户配置创建的沙箱中修复维护问题。修改由 CI 流水线验证，失败则继续迭代，再提交通过检查的拉取请求。公司报告超过八成任务由故障自动触发，任务转为完成拉取请求的比例较上线时翻倍以上；另有预测性测试选择减少测试耗时。

### 用途

提供可复用的工程模式：把已有 CI 环境作为执行与验证基础，将修复生成、测试反馈和人工代码审查连接起来。

### 证据与限制

通过流水线仅说明满足已配置检查，不等于代码全面正确；平均测试时间减少百分之七十五对应 Smarter Testing，不能全部归因于 Claude 的修复能力。

[原文](https://claude.com/customers/circleci)
