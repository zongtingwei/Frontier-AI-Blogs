# OpenAI 如何在内部安全部署 Codex 编码代理

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-08

博客介绍 OpenAI 在内部部署 Codex 编码代理的安全控制方式：通过沙箱定义执行边界，配合审批策略决定何时需要人工确认；网络策略只允许预期目标、拦截陌生域名；凭证存入 OS keyring 并绑定 ChatGPT 企业工作区。此外通过云托管配置、macOS 托管偏好和本地 requirements 文件强制统一基线，并利用 OpenTelemetry 导出代理日志供合规平台和 AI 安全分诊代理分析。

### 用途

帮助安全团队和企业参考代理类工具的部署治理模式，包括沙箱与审批组合、网络访问限制、身份凭证管理和代理原生日志的审计用法。

### 证据与限制

内容为 OpenAI 介绍其自身部署实践，部分能力（如 Auto-review 模式、合规平台日志）的可用性随产品和订阅版本而异；博客未提供安全效果的量化评估数据。

[原文](https://openai.com/index/running-codex-safely)
