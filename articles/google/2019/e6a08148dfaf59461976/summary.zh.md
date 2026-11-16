---
article_id: e6a08148dfaf59461976
source_content_hash: bc32e7b28f964fd9ecac283e94a52274c37c91cd70e60c4379624efc4ef5eb0b
generated_at: '2026-11-16T12:49:28+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: bc32e7b28f964fd9ecac
source_anchor: We’re now adding a diagnostics page for all admins to validate their
  MTA-STS configurations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:27+00:00'
  source_content_hash: bc32e7b28f964fd9ecac283e94a52274c37c91cd70e60c4379624efc4ef5eb0b
  reading_scope: full_text
---

# 在 Admin console 验证 MTA-STS 配置

博客介绍 Gmail 管理员可在 Admin console 使用诊断页面验证 MTA-STS 和 TLS reporting 配置。若域配置不正确，页面会显示建议配置，帮助管理员设置新的 MTA-STS；该功能默认开启，所有 G Suite 版本可用，终端用户无需操作。

**阅读价值：**适用于管理员在 Gmail 高级设置中检查域的邮件传输安全配置，定位错误并依据建议完成 MTA-STS 设置。

**证据与限制：**页面提供配置验证和建议，不等同于已完成全部邮件安全部署，也没有给出实际拦截效果或安全收益数据。博客描述的是 2019 年 G Suite Admin console 路径和逐步发布范围。

[原文](https://workspaceupdates.googleblog.com/2019/10/validate-your-mta-sts-configurations.html)
