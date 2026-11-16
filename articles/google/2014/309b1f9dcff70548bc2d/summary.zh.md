---
article_id: 309b1f9dcff70548bc2d
source_content_hash: 3223603651211fbf109808ff6ce27839eae6cfb59af261b980e961a6cdb3a4ee
generated_at: '2026-11-16T12:44:52+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 3223603651211fbf1098
source_anchor: the launch of the interstitial prompt was temporarily rolled back for
  all domains
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:51+00:00'
  source_content_hash: 3223603651211fbf109808ff6ce27839eae6cfb59af261b980e961a6cdb3a4ee
  reading_scope: full_text
---

# 登录挑战与身份验证功能更新说明

博客介绍2014年5月宣布的登录挑战功能，旨在防止盗号者即使获取用户名和密码也无法访问域账户。该功能逐步推出时，使用 SSO 的域中的许多用户意外看到要求输入电话号码验证身份的提示，引发混淆和升级至管理员的事件。官方随后临时回撤了所有域的插页提示，待完全排除 SSO 域后重新发布，并计划当年晚些时候为 SSO 域启用登录挑战。

**阅读价值：**解释了 SSO 域用户为何看到身份验证提示，说明当时功能回撤及后续计划，方便管理员向用户澄清和评估2步验证部署。

**证据与限制：**这是产品发布说明而非安全研究报告；SSO 域启用时间表仅为当时计划；原文鼓励启用2步验证属于产品建议。

[原文](https://workspaceupdates.googleblog.com/2014/06/an-update-on-identity-verification-and.html)
