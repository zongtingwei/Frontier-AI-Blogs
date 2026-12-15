---
article_id: 6f71303a88d8ce7acf60
source_content_hash: 8a3f035c817e6875543b12b962b71fb62f2187cdd5d922bc0ce9c040dcfb64ff
generated_at: '2026-12-15T03:52:29+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 8a3f035c817e6875543b
source_anchor: You can list the plugins in your organization, publish new plugins
  and versions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:52:28+00:00'
  source_content_hash: 8a3f035c817e6875543b12b962b71fb62f2187cdd5d922bc0ce9c040dcfb64ff
  reading_scope: full_text
---

# Plugins API 正式发布并支持企业插件管理

博客介绍，Plugins API 当时已正式发布，符合条件的 Claude Enterprise 组织可从自有工具列出插件、发布插件及版本、指定成员使用的版本和访问权限，并下载版本文件审查或在连接前检查 Git marketplace 内容。发布流水线可用它上传新版本，出现故障时切回成员先前使用的版本。

**阅读价值：**便于将插件发布、版本固定、访问控制和回滚纳入组织现有的管理工具及发布流程。

**证据与限制：**仅限符合条件的 Claude Enterprise 组织。主要所有者须在 Organization settings > API 创建 Enterprise Admin API key；查看插件需 read:plugins，发布、设版本或改访问权限需 write:plugins。

[原文](https://claude.com/changelog/plugins-api-is-generally-available)
