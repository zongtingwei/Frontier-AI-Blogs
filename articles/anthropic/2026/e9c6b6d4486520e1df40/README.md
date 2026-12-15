# Claude Enterprise 推出 Auto 模型路由器（beta）

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-14

博客介绍 Claude Enterprise 的模型路由器 Auto：管理员开启后，Claude 读取每个新对话的第一条消息，在 Haiku 5.5、Sonnet 5.5 和 Opus 5.5 中选择模型并设定 effort 级别，选定后对话一般保持该模型以复用提示缓存。Anthropic 测试中 Auto 整体成本大致中性，但此前默认用较小模型的组织成本略升。Auto 为自愿开启，开启后将覆盖三款模型的使用限制，且不支持零数据保留、HIPAA 配置等部分组织。

### 用途

帮助企业管理员了解 Auto 的模型匹配规则、成本影响、Analytics 中的效果度量方式及访问限制，用于评估是否在企业内启用。

### 证据与限制

成本数据来自 Anthropic 内部测试，因组织而异；功能处于 beta，模型匹配规则可能随新模型发布变化。

[原文](https://claude.com/resources/articles/auto-model-router)
