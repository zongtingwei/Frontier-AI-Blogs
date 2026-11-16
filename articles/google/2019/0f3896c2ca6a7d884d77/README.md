# SSO + 网络掩码域可强制用户下次登录时重置 Google 密码

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-05-23

博客介绍一项管理控制更新：此前通过 SAML 使用第三方身份提供商（IdP）的客户无法执行“要求更改密码”设置。当时，配置了网络掩码的 SSO 域管理员可在管理控制台或通过 Admin SDK 开启该设置，强制用户下次登录时更改其 G Suite 或 Cloud Identity 的 Google 密码。

### 用途

管理员可判断自己的域是否适用：在管理控制台的“安全 > 网络掩码”查看是否已配置网络掩码；适用于需要为使用 G Suite 凭据登录的用户生成临时密码并强制更换的场景。

### 证据与限制

仅影响同时配置了 SAML IdP SSO 和网络掩码的域；无网络掩码的 SSO 域该选项保持关闭且无法开启。 Rapid Release 与 Scheduled Release 域当时均立即可用，适用于所有 G Suite 版本。

[原文](https://workspaceupdates.googleblog.com/2019/05/force-password-reset-3rd-party-identity.html)
