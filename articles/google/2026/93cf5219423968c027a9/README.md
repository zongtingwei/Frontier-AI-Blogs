# Google Labs 发布 Stitch Loop：面向产品上线后持续优化的长时运行代理

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-18

博客介绍 Stitch Loop，一个连接代码库与实时产品指标的长时运行产品代理，通过 GitHub 集成、180 多个集成、自定义 MCP 服务器或本地上传获取产品上下文。每个循环按建议、方案、构建、反思四步运行，在云端沙箱写代码并开 GitHub PR，需人工批准后才合并。内置安全（结合 Gemini 4 Carbon 与 CodeMender）、延迟、可访问性三个默认循环，支持自定义循环与 Slack 集成。

### 用途

了解如何为编码代理补充上线后的持续维护能力，包括循环工作流的四步机制、通过 Stitch CLI 和 MCP 与现有代理协作的方式，以及安全、延迟、可访问性等开箱即用的优化场景。

### 证据与限制

内容为官方发布博客，属产品介绍；waitlist 刚开放、Google AI Ultra 用户优先，实际效果与可用性以正式上线为准。产品性能和安全修复效果均为官方自述，无第三方评测。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-loop)
