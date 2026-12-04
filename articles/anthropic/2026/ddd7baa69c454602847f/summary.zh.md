---
article_id: ddd7baa69c454602847f
source_content_hash: 3907826bca4bd7a6b477527d5cd51bc412e92847383ea5d98ec09c744565e390
generated_at: '2026-12-04T12:15:47+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 3907826bca4bd7a6b477
source_anchor: Sandboxed commands on Linux can now create user namespaces when you
  set
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:46+00:00'
  source_content_hash: 3907826bca4bd7a6b477527d5cd51bc412e92847383ea5d98ec09c744565e390
  reading_scope: full_text
---

# Claude Code Linux 沙箱可支持 Chromium 用户命名空间

博客介绍，在 Linux 上将 `sandbox.allowNestedUserNamespaces` 设为 `true` 后，沙箱命令可创建 user namespaces，从而运行 Chromium 等需要该能力的工具，让浏览器测试继续保留沙箱配置。代价是沙箱命令中的代码可能最终在沙箱外运行，因此启用时不能依赖任何沙箱限制，只应在确有需要处开启。

**阅读价值：**为 Linux 浏览器测试提供具体配置开关，并明确提示何时不宜把它当作安全隔离措施。

**证据与限制：**该功能会实质削弱沙箱边界；博客未提供适用发行版、兼容范围或安全测试数据。

[原文](https://claude.com/changelog/claude-code-sandbox-user-namespaces)
