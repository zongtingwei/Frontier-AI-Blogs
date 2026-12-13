# Vapi 用 Claude 构建自然语言语音代理工具 Composer 客户案例

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

博客介绍 Vapi 基于 Claude 和 Claude Agent SDK 开发 Composer：一个通过自然语言对话帮助用户创建、配置和调试语音 AI 代理的助手。团队经对比测试选择 Claude，主要因其函数调用可靠性和输出一致性，5 人团队用 2.5 个月将 Composer 推向正式发布。官方数据显示 Composer 用户达到 100 通话分钟的可能性接近 3 倍，首次调用失败后使用 Composer 的用户恢复率提高 3 倍，自然语言引导使初始激活（10 通话分钟）翻倍。

### 用途

了解企业平台如何用 Claude Agent SDK 构建生产级智能代理，包括多模型对比测试方法、模块化代理架构设计（运行时路由器、工具目录与工具搜索）、以及以激活率为指标的落地效果评估方式。

### 证据与限制

数据来自 Anthropic 官方客户案例和 Vapi 自报指标，为对比非 Composer 用户的观察性结果，未说明是否控制自选择偏差；模型可靠性评价基于 Vapi 自测，无第三方验证。

[原文](https://claude.com/customers/vapi)
