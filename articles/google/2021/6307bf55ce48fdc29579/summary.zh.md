---
article_id: 6307bf55ce48fdc29579
source_content_hash: 15187d7fa848b08cf8dace4490e25b4ad5f31886b012142c6862a76b0ddab008
generated_at: '2026-11-16T11:52:54+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 15187d7fa848b08cf8da
source_anchor: A new right-click menu to easily view a recipient's full name and email
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:53+00:00'
  source_content_hash: 15187d7fa848b08cf8dace4490e25b4ad5f31886b012142c6862a76b0ddab008
  reading_scope: full_text
---

# Gmail 收件人 To/Cc/Bcc 字段视觉改进

博客介绍 Gmail 撰写邮件时 To、Cc、Bcc 字段的多项改进：新增右键菜单可查看完整邮箱、编辑联系人显示名称、复制邮箱地址和打开信息卡；收件人显示头像标签；外部联系人高亮提示（未互动过的外部联系人还会显示警告横幅）；重复收件人显示对勾标记；新增邮箱格式校验防止无效字符串生成收件人标签。同组织内不同域名不再被视为外部。Chrome 扩展若依赖原撰写界面需检查兼容性。

**阅读价值：**用户可更准确地管理收件人、识别外部收件人并避免格式错误；维护依赖 Gmail UI 的 Chrome 扩展的开发者可在正式发布前用 Rapid 发布测试账户验证集成。

**证据与限制：**编辑收件人显示名称的功能不适用于 Education Fundamentals、Education Standard、Education Plus 及 Teaching and Learning Upgrade 客户；邮箱校验仅检查格式，不验证地址有效性。

[原文](https://workspaceupdates.googleblog.com/2021/10/visual-updates-for-composing-email-in-gmail.html)
