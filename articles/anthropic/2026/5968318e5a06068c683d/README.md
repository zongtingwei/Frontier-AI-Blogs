# 消息线程减少逐轮重发完整对话

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-02

博客介绍，消息线程首次请求发送完整对话并启动 thread，后续仅发送新消息和上一响应的 ID；当时已为多数 Claude Code 用户默认开启。官方报告，Claude Code 中 500K 至 1M token 请求的首 token 中位等待时间约下降 35%。自行调用需添加 thread 参数和 message-threads-2026-08-12 beta 请求头，功能当时已在指定 API 与云平台公开测试。

### 用途

长对话应用可据此减少重复传输，并在改造请求时明确所需参数、响应 ID 和测试版请求头。

### 证据与限制

35% 是特定 token 区间的中位结果，不代表所有请求；线程在最后请求 5 分钟后过期，并在最后使用后 1 小时内删除。公开测试范围当时仅包括 Claude API、AWS 上的 Claude Platform、Google Cloud 上由 Anthropic 管理的 Claude Models 和 Microsoft Foundry 中的 Claude。

[原文](https://claude.com/changelog/message-threads)
