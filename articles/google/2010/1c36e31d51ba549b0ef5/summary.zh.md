---
article_id: 1c36e31d51ba549b0ef5
source_content_hash: edb2e2c7d8ab0c39b2c04593021f3c0fcf4e2ec7bcd6c0c817dcfc933bde78a0
generated_at: '2026-11-16T12:46:29+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: edb2e2c7d8ab0c39b2c0
source_anchor: you now need to also verify that you actually have permission to forward
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:28+00:00'
  source_content_hash: edb2e2c7d8ab0c39b2c04593021f3c0fcf4e2ec7bcd6c0c817dcfc933bde78a0
  reading_scope: full_text
---

# Gmail 要求验证过滤器转发与自动转发地址

博客宣布 Gmail 当时开始要求：在设置转发邮件的过滤器或自动转发时，需验证用户确实有权限向目标地址转发，类似“自定义发件人”功能的地址验证。Premier 和 Education 版用户可豁免三类地址：本域名、本域名子域名，以及作为 Google Apps 账户一部分配置的域名别名；其他情况会向目标地址发送验证邮件。Email Settings API 配置转发时，需验证而未验证的地址将导致设置失败。

**阅读价值：**帮助管理员理解当时 Gmail 转发验证规则、各版本豁免条件，以及邮件列表和 Email Settings API 场景下的处理方式。

**证据与限制：**为2010年5月的历史政策变更公告，适用版本为 Standard、Premier、Education 和 Partner Edition，支持 Gmail 全部语言，不代表当前的验证规则。

[原文](https://workspaceupdates.googleblog.com/2010/05/gmail-now-requires-verification-of.html)
