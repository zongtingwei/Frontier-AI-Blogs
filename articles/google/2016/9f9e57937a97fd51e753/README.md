# Gmail 新增附件合规过滤器：可处理带密码保护的 Office 文件

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-10-20

博客介绍 Gmail 推出新的附件合规过滤器，可检测附件中的 Office 文件（如 Microsoft Office 或 LibreOffice 文档）是否设置了密码保护（即加密），管理员可据此定义处理动作，例如拒绝邮件、按附件类型或名称检测、重新路由、添加邮件头、在主题前加字符串、剥离附件并附加提示通知等。过滤器仅由附件是否密码保护触发。

### 用途

医疗、金融等受监管行业需要以未加密方式存储邮件副本的 G Suite 管理员，可利用该过滤器在管理控制台制定密码保护 Office 文件的处理规则。

### 证据与限制

仅限管理员使用，面向所有 G Suite 版本；过滤器只判断是否密码保护，不检测文件其他内容。

[原文](https://workspaceupdates.googleblog.com/2016/10/admins-can-take-action-on-password-protected-office-files.html)
