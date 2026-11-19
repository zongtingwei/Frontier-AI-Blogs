# Claude Platform 推出关联计费（Linked Billing）beta 功能

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-17

博客介绍 Claude Platform 的 beta 版关联计费：第三方平台（如编码代理、工作流自动化工具）可让终端客户支付 Claude API 用量，无需共享 API 密钥，用量直接计入客户的 Claude Platform 组织。客户可逐个批准平台、设置月度支出上限并随时解除关联；平台无需托管密钥或自建计费，可在 Console 或 Usage and Cost Analytics API 中查看各客户用量，并按请求选择由平台或客户付费。当时已支持的平台包括 Asana、Linear、Railway、Warp、Ramp 等。

### 用途

帮助平台方和 Claude Platform 客户评估是否采用关联计费：了解免共享 API 密钥的安全机制、上线步骤（Console 创建应用并按文档接入）以及支出限额与用量可见性等功能边界。

### 证据与限制

功能当时处于 beta 阶段；请求在平台方组织运行，客户组织内的 IP 白名单、加密密钥、数据保留等设置不适用；文中引用的平台评价为各方自述，非独立评测。

[原文](https://claude.com/resources/articles/linked-billing-on-claude-platform)
