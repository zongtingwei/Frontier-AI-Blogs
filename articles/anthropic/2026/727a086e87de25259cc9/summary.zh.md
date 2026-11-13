---
article_id: 727a086e87de25259cc9
source_content_hash: a3c9832770850cc28fbce131eaef19c86ce9fd276c650ba9b9a872b3c353a319
generated_at: '2026-11-13T06:42:10+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d7ddd7ec46923
source_anchor: is sent to Anthropic for inference, and the session transcript is stored
validation: schema, Chinese text, exact source anchor, source version
---

# 在自有计算基础设施上运行 Claude Code 会话

文章介绍当时处于公开测试阶段的 Claude Code 自托管环境，可从网页、移动端、桌面端或例行任务启动会话，由客户网络内的 runner 执行，并支持固定容量和按需扩缩。仓库检出、构建产物及会话文件留在客户基础设施，但提示、回复和工具结果仍发送至 Anthropic 推理并保存会话记录；每个会话使用独立检出目录，平台团队负责运维。

**阅读价值：**帮助企业判断内部网络访问、自定义工具链和合规需求是否值得承担自托管成本，同时明确执行位置与推理数据流的区别。

**证据与限制：**自托管执行不等于本地模型推理或数据完全不出站；当时仅面向 Team 和 Enterprise 组织、默认关闭且不支持 ZDR，需要持续维护 runner 镜像及相关编排服务。

[原文](https://claude.com/resources/articles/run-claude-code-sessions-on-your-own-compute)
