---
article_id: 8a75c0e262dacc5cd5ab
source_content_hash: a45d2136d7dd62d0bc6e07e9bebd6763ac2f3d22fad7d32ccb1f4ddafe273ed7
generated_at: '2026-11-16T12:44:07+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: a45d2136d7dd62d0bc6e
source_anchor: Google scans the recipient list, including addresses in CC to determine
  its risk level
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:06+00:00'
  source_content_hash: a45d2136d7dd62d0bc6e07e9bebd6763ac2f3d22fad7d32ccb1f4ddafe273ed7
  reading_scope: full_text
---

# Gmail 新增意外外部回复警告，默认开启

博客介绍 G Suite 的 Gmail 安全功能：当用户回复来自域外且不在联系人中的发件人时显示警告，以防伪造邮件、冒充及误发。回复时 Google 会扫描收件人列表（含 CC），若收件人属外部组织、不在联系人中或非经常往来对象则弹出警告；用户可确认后继续，且对该收件人不再重复警告。次要域和域别名视同主域。功能默认开启，可在 Admin console 的 Advanced Gmail settings 中按组织单位或整个域切换开关；公告更正了此前"默认关闭"的描述。

**阅读价值：**管理员可了解该警告的触发逻辑和默认状态，决定是否按组织单位关闭，并利用帮助中心文章向用户说明预期行为。

**证据与限制：**为2017年发布说明，反映当时的触发规则与默认配置。

[原文](https://workspaceupdates.googleblog.com/2017/05/gmail-unintended-external-reply-warnings.html)
