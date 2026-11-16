---
article_id: d49aaddcf54ea21aa37d
source_content_hash: 3689804334ceb42b5ca05576da364ecd25f3fd9581d430935fcf5e40411696ee
generated_at: '2026-11-16T12:42:07+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 3689804334ceb42b5ca0
source_anchor: transfer calls to a person with Google Voice in addition to a phone
  number
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:06+00:00'
  source_content_hash: 3689804334ceb42b5ca05576da364ecd25f3fd9581d430935fcf5e40411696ee
  reading_scope: full_text
---

# Google Voice 自动接线员支持按用户转移来电

博客介绍 Google Voice 自动接线员（auto attendant）新增配置选项，除转移至电话号码外，还可将来电直接转移至拥有 Google Voice 的具体用户。管理员在管理控制台 Apps > G Suite > Google Voice 中选择“Transfer type”下的“User”并输入用户邮箱即可，无需查找用户号码；转移到电话号码的选项仍然可用。

**阅读价值：**管理员可为组织设置按键菜单（如按1转支持、按2转销售），并直接按用户邮箱配置转移，简化控制台配置流程。

**证据与限制：**仅管理员操作，面向 Google Voice Enterprise 用户；该功能默认关闭；2019年8月8日起1-3天内完成发布。

[原文](https://workspaceupdates.googleblog.com/2019/07/easier-auto-attendant-configuration.html)
