---
article_id: 06aaaf83720d8ab42577
source_content_hash: 8723378b77db6717b0f707e56703658217a2833df0dedb21cf2fc0624d4d8ba7
generated_at: '2026-11-16T12:44:08+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8723378b77db6717b0f7
source_anchor: change styles based on width, rotation, and resolution, allowing for
  more responsive formatting
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:07+00:00'
  source_content_hash: 8723378b77db6717b0f707e56703658217a2833df0dedb21cf2fc0624d4d8ba7
  reading_scope: full_text
---

# Gmail 与 Inbox 支持响应式邮件设计（CSS media queries）

博客宣布自2016年9月29日后，Gmail 和 Inbox by Gmail 将支持 CSS media queries，邮件设计者可根据屏幕宽度、旋转方向和分辨率调整样式，使邮件在电脑、手机（竖屏）和平板（横屏）上按预期呈现。文中给出示例代码，并列出开发者文档中的完整受支持 CSS 规则清单。

**阅读价值：**邮件设计者可据此编写响应式邮件模板，参考官方文档确认受支持的 CSS 规则。

**证据与限制：**支持范围以当时开发者文档列出的规则为准；为渐进推送（超过3天）；博客未提供渲染效果统计数据。

[原文](https://workspaceupdates.googleblog.com/2016/09/emails-optimized-for-every-screen.html)
