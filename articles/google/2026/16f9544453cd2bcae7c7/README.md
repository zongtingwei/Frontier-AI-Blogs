# 通过 Foundation Models 框架与 Xcode 向 Apple 开发者提供 Gemini

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-08

博客在2026年6月9日更新时介绍，Gemini 经 Firebase Apple SDK 接入 Apple Foundation Models 框架，相关集成当时处于预览阶段。原文列出的适用系统从 iOS、macOS、iPadOS、visionOS 和 watchOS 27 起，可通过共享 API 切换本地与云端模型。文章还介绍 Firebase AI Logic 免维护独立后端、App Check 防滥用，以及在 Xcode 配置 Gemini 执行代码审查、修复和功能开发，并区分个人与企业认证方式。

### 用途

为 Apple 开发者评估本地与云端推理切换、通过 Firebase 接入模型及配置 Xcode 智能体工作流提供入口；个人可使用 Google AI Studio 的 API 密钥，企业可通过 Gemini Enterprise Agent Platform 获取密钥以使用组织配额与数据隐私参数。

### 证据与限制

框架集成当时为预览版，需满足文中列出的系统版本条件。降低成本、减少延迟和加快开发属于官方描述，原文没有量化测试；App Check 的防滥用说明也不构成完整安全验证。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/bringing-gemini-models-to-apple-developers)
