# 密码管理器如何应对数据泄露与钓鱼风险

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-02-07

博客介绍当时 Google Password Manager 的多层防护：在 Chrome 和 Android 中管理凭据，通过域名匹配控制自动填充，并使用 Password Checkup 提醒弱密码或已泄露凭据。官方称该检查每天覆盖超过10亿个密码，并借助 Protected Computing 保护检查过程中的密码隐私；文章还介绍支持 passkeys 的 Android Credential Manager 初始测试版及向无密码认证发展的方向。

### 用途

可用于理解凭据存储、域名匹配和泄露提醒各自解决的问题，并为评估密码管理器及应用认证迁移提供功能参考。

### 证据与限制

功能和检查规模来自官方介绍，未提供独立攻击测试或泄露检测准确率；域名匹配说明针对自动填充流程，不能视为阻止所有钓鱼或账号失陷的保证，测试版描述属于当时状态。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/why-password-managers-are-your-safety-net-during-a-data-breach)
