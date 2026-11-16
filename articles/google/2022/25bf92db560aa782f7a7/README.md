# 在出站 SAML 响应中发送群组成员信息

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-05-23

管理员现在可以配置 SSO，在用户通过 SAML SSO 登录应用时，将群组成员信息作为 SAML 响应的一部分发送。应用可以利用这些属性评估用户授权并实现其他业务逻辑；原有用户属性发送能力仍可配置。

### 用途

适合需要按群组成员身份进行应用授权、访问控制或业务流程判断的组织。

### 证据与限制

该功能需要管理员配置群组成员映射和 SAML SSO；终端用户没有直接影响。博客所述功能从 2022 年 5 月 23 日起逐步推出。

[原文](https://workspaceupdates.googleblog.com/2022/05/group-membership-info-outbound-saml-responses.html)
