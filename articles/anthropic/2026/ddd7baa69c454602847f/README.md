# Claude Code Linux 沙箱可支持 Chromium 用户命名空间

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-20

博客介绍，在 Linux 上将 `sandbox.allowNestedUserNamespaces` 设为 `true` 后，沙箱命令可创建 user namespaces，从而运行 Chromium 等需要该能力的工具，让浏览器测试继续保留沙箱配置。代价是沙箱命令中的代码可能最终在沙箱外运行，因此启用时不能依赖任何沙箱限制，只应在确有需要处开启。

### 用途

为 Linux 浏览器测试提供具体配置开关，并明确提示何时不宜把它当作安全隔离措施。

### 证据与限制

该功能会实质削弱沙箱边界；博客未提供适用发行版、兼容范围或安全测试数据。

[原文](https://claude.com/changelog/claude-code-sandbox-user-namespaces)
