# Trusted Types扩展至Gmail以防护DOM XSS

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-01-12

Google将Trusted Types扩展到Gmail，通过限制DOM API对字符串的使用来降低DOM跨站脚本攻击风险。新强制模式要求第三方扩展在向DOM API赋值时使用typed objects；开发者可移除问题代码、使用safevalues或DOMPurify，或创建Trusted Types policy。

### 用途

适合维护会修改Gmail DOM的Chrome扩展的开发者，用于提前整改代码并减少启用强制策略后的功能中断。

### 证据与限制

该功能没有管理员控制项或终端用户设置，且不保证消除所有网页安全风险。未完成兼容改造的第三方扩展，其DOM操作可能被浏览器阻止。

[原文](https://workspaceupdates.googleblog.com/2024/01/extending-trusted-types-to-gmail.html)
