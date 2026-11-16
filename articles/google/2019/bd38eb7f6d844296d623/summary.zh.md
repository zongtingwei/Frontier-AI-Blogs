---
article_id: bd38eb7f6d844296d623
source_content_hash: cf5abbaef282d2a79bcbaecc01e53a97020854e9d2667d3193966532d3274494
generated_at: '2026-11-16T12:42:37+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: cf5abbaef282d2a79bcb
source_anchor: improves email security by requiring authentication checks and good
  encryption for email in transit
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:36+00:00'
  source_content_hash: cf5abbaef282d2a79bcbaecc01e53a97020854e9d2667d3193966532d3274494
  reading_scope: full_text
---

# Gmail 以 MTA-STS 标准增强邮件安全

博客介绍 Gmail 以 beta 形式开始强制执行 SMTP MTA Strict Transport Security（MTA-STS，RFC 8461），要求邮件传输中的认证检查与良好加密，用于防范普遍监控和中间人攻击。G Suite 管理员可在 DNS 中为收信配置 MTA-STS 策略，安全中心（限 Enterprise 版）会提供策略建议；Gmail 强制执行后恶意拦截邮件将退回，对端策略配置错误也可能导致退信。

**阅读价值：**指导管理员理解 MTA-STS 的作用、潜在退信原因及配置方法，并建议通信方同样部署该策略。

**证据与限制：**域级 MTA-STS 策略默认关闭，需自行启用；安全中心建议仅限 G Suite Enterprise 与 Enterprise for Education；当时处于 beta 强制阶段。

[原文](https://workspaceupdates.googleblog.com/2019/04/gmail-making-email-more-secure-with-mta-sts.html)
