---
article_id: ca6afe9a2dc439840bc2
source_content_hash: 61cbf0e94ae06c8145ef8589ee7ca6b8eb1028a5ae582a85cc3ba71c1172e3c1
generated_at: '2026-12-12T02:41:16+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 61cbf0e94ae06c8145ef
source_anchor: people can direct Claude to read pages, click, type, and fill in forms
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-12T02:41:15+00:00'
  source_content_hash: 61cbf0e94ae06c8145ef8589ee7ca6b8eb1028a5ae582a85cc3ba71c1172e3c1
  reading_scope: full_text
---

# Claude Desktop 第三方版内置浏览器

博客介绍，当时 Claude Desktop on third-party (3P) 已提供默认关闭的内置浏览器，用户可指示 Claude 读取网页、点击、输入和填写表单。启用后会出现 Browser 面板，用户登录并批准网站后，Claude 可处理其可见页面，包括登录后的页面；管理员可限定允许打开的网站。

**阅读价值：**供企业管理员配置网页操作能力，并通过站点白名单控制 Claude 可访问的范围。

**证据与限制：**仅适用于由组织配置模型推理提供商的第三方版；启用需修改托管配置并重启，或通过 Enterprise Admin Console 操作，不代表其他版本当时也支持。

[原文](https://claude.com/changelog/desktop-3p-built-in-browser)
