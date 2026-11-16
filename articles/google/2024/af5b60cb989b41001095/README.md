# 客户端加密 Google Meet 通话支持外部参会者

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-04-23

Google Meet 客户端加密通话支持邀请外部参会者，包括没有 Google 账户的用户。管理员需开放外部访问并指定身份提供商；外部用户按提供商支持的方式验证身份，且只有直接受邀者可加入。博客将其定位为扩展客户端加密会议的隐私与合规能力。

### 用途

适合使用客户端加密 Meet、又需要与组织外合作方开会的 Enterprise Plus 和 Education Standard/Plus 客户，可据此配置 IdP、KACLS 和访客访问策略。

### 证据与限制

功能当时仅适用于指定 Workspace 版本，管理员必须更新 IdP/KACLS 配置；身份验证方式取决于第三方提供商，博客未给出安全效果或参会规模数据。

[原文](https://workspaceupdates.googleblog.com/2024/04/external-participants-client-side-encrypted-google-meet-calls.html)
