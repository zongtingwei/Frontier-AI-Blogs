# Claude 推理钩子新增上传文件检查功能

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-04

博客宣布 claude.ai 的推理钩子现可检查聊天和经典项目中上传的文件。企业组织的端点可依据文件详情、Microsoft 敏感度标签或内容，在 Claude 存储前允许或拒绝该文件。文件检查目前为 beta 功能，仅面向 Claude Enterprise，默认关闭，由 Owner 在组织设置的 Inference hooks 中开启。

### 用途

帮助企业管理员了解如何配置上传文件的入站审查，在存储前拦截不合规文件，具体开关位置为 Organization settings > Data and privacy > Inference hooks。

### 证据与限制

该功能当时处于 beta 阶段，仅适用于 Claude Enterprise 套餐且默认关闭；博客为变更日志，未提供配置细节或测试结果，需参考官方文档。

[原文](https://claude.com/changelog/inference-hooks-check-uploaded-files)
