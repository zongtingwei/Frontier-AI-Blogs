# Claude Code 更新：组织可自定义模型列表并显示合同价格

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-25

博客介绍 Claude Code 新增 modelPicker 管理设置，组织可决定开发者在 /model 下看到的模型列表，包括 Amazon Bedrock 和 Google Cloud 模型 ID，可添加或替换内置模型。modelPricing 设置使 /cost、状态栏和遥测数据按组织合同价格而非标价计算。此外不允许 API 密钥的组织中，开发者可通过 /login 直接用 Console 账户登录。

### 用途

管理员可据此配置企业环境下的模型白名单、按实际合同价显示费用统计，并简化无 API 密钥团队的登录流程。

### 证据与限制

属于官方 changelog 中的产品更新说明，描述当时新增的管理设置与登录方式，不涉及功能效果评测数据。

[原文](https://claude.com/changelog/claude-code-model-picker-setting)
