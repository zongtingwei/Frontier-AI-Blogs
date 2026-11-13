# Spotify 报告借助 Claude Agent SDK 将代码迁移工程耗时最多减少90%

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Spotify 将 Claude Agent SDK 接入 Fleet Management，以自然语言驱动跨仓库代码迁移，覆盖 Java 类型转换、框架升级及依赖上下文的配置修改。智能体提交拉取请求前执行格式化、静态检查、构建和测试，工程师可通过版本化提示词或 Slack 发起任务。企业报告每月超过650个智能体生成的拉取请求合入生产，迁移工程耗时最多减少90%。

### 用途

适合大型代码库平台团队参考，尤其是如何依托组件标准化、明确所有权、版本化提示词和自动验证，把语义迁移接入既有工程流程。

### 证据与限制

效率和合入数量为企业自报，未给出统一任务样本、完整统计方法或缺陷率；最多90%不代表所有迁移。更深入的 CI 集成及 macOS、iOS 扩展属于后续计划。

[原文](https://claude.com/customers/spotify)
