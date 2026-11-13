# 在自有计算基础设施上运行 Claude Code 会话

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-06

文章介绍当时处于公开测试阶段的 Claude Code 自托管环境，可从网页、移动端、桌面端或例行任务启动会话，由客户网络内的 runner 执行，并支持固定容量和按需扩缩。仓库检出、构建产物及会话文件留在客户基础设施，但提示、回复和工具结果仍发送至 Anthropic 推理并保存会话记录；每个会话使用独立检出目录，平台团队负责运维。

### 用途

帮助企业判断内部网络访问、自定义工具链和合规需求是否值得承担自托管成本，同时明确执行位置与推理数据流的区别。

### 证据与限制

自托管执行不等于本地模型推理或数据完全不出站；当时仅面向 Team 和 Enterprise 组织、默认关闭且不支持 ZDR，需要持续维护 runner 镜像及相关编排服务。

[原文](https://claude.com/resources/articles/run-claude-code-sessions-on-your-own-compute)
