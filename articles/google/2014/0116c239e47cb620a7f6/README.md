# Google Docs 和 Sheets 插件支持可安装触发器

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2014.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2014-10-01

Google Docs 和 Sheets 插件现在可以通过程序创建和管理可安装的 Apps Script 触发器。Sheets 插件支持 change、edit、open 和 form-submit，Docs 插件新增 open 触发器，因此可响应表单提交、单元格编辑等操作；博客以 Yet Another Mail Merge 自动发信为例。

### 用途

适合为插件接入用户操作事件、表单自动化、授权调用和邮件处理流程。

### 证据与限制

插件中的可安装触发器行为与普通触发器略有不同，博客特别提示不会发送“Summary of failures”邮件；具体限制需查看当时文档。

[原文](https://workspaceupdates.googleblog.com/2014/10/installable-triggers-in-add-ons-for.html)
