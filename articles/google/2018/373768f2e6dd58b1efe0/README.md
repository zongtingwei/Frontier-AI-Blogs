# 更细致控制组织内可运行的 Apps Script 项目

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-08-02

博客介绍 Admin console 的 G Suite API permissions 设置新增两类控制范围。管理员可限制请求高风险 Apps Script Runtime 作用域（如 UrlFetch、Container UI）的项目，也可限制请求 Apps Script API 作用域（如管理项目和部署）的项目，并通过白名单允许连接应用。

### 用途

组织可据此收紧 Apps Script、App Maker 应用、插件及相关云项目的高风险权限访问，减少未经批准的项目运行范围。

### 证据与限制

这些设置控制的是请求特定 OAuth 作用域的项目，不能概括为阻止所有脚本；功能面向管理员，原文未提供具体默认策略或安全效果数据。

[原文](https://workspaceupdates.googleblog.com/2018/08/apps-script-projects.html)
