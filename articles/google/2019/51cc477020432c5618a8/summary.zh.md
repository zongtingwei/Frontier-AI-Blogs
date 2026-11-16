---
article_id: 51cc477020432c5618a8
source_content_hash: f1e29642a66e80e48adfba68a0ee7e845b5e94060f21faa30148dd15f714ee03
generated_at: '2026-11-16T12:48:52+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f1e29642a66e80e48adf
source_anchor: restrict the use of codes to the same device or network that they were
  generated on
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:52+00:00'
  source_content_hash: f1e29642a66e80e48adfba68a0ee7e845b5e94060f21faa30148dd15f714ee03
  reading_scope: full_text
---

# 安全代码新增限制为同一设备或网络使用的选项

博客介绍安全代码的新限制模式：管理员可允许用户仅在生成代码的同一设备或本地网络使用代码，以降低部分潜在风险；也可继续允许远程服务器或虚拟机等远程访问场景。管理员可在 Advanced security settings 中选择三种策略，现有用户设置不会因发布自动改变。

**阅读价值：**适用于需要兼容不直接支持安全密钥的旧式平台，同时希望限制代码跨设备或跨网络使用的组织。

**证据与限制：**博客将安全代码描述为一次性登录代码，并说明新选项默认关闭、可按域、组织单位或群组定制；它没有提供漏洞减少或安全效果的实测数据。

[原文](https://workspaceupdates.googleblog.com/2019/12/make-security-codes-more-secure-restrict.html)
