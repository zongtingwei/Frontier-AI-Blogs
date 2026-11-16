# 在管理控制台创建、删除和轮换 SAML X.509 证书

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-08-02

博客介绍管理员可在 Admin console 自主管理 SAML 应用使用的 X.509 证书：查看正在使用的证书、识别即将到期的证书、创建新证书并将其分配给应用。证书初次安装时关联到 SAML 应用，生命周期为五年；证书到期后，用户无法通过基于 SAML 的 SSO 登录关联应用。只有超级管理员能查看证书到期状态并执行操作。

### 用途

可在证书到期或疑似泄露时由管理员直接轮换证书，减少依赖 Google Support 的维护流程，降低 SAML 登录中断风险。

### 证据与限制

只有超级管理员可查看到期状态和操作证书；功能面向管理员并采用渐进式发布。原文未说明轮换过程中的停机、通知或回滚行为。

[原文](https://workspaceupdates.googleblog.com/2017/08/easily-create-delete-and-rotate-x509.html)
