# G Suite 管理员可禁用短信或语音验证码作为两步验证方式

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-03-14

博客介绍 G Suite 新增管理员策略：可禁用电话类两步验证（2-Step Verification）方式，阻止域内用户使用短信和语音验证码进行双因子认证。管理员可在管理控制台 Security > Advanced security settings 下按 OU/群组应用该策略，默认不启用。

### 用途

管理员可通过该策略强制用户使用安全密钥、Google Authenticator 或 Google Prompt 等更安全的验证方式，提升账户安全；博客还提示需参考帮助中心避免仅有短信/语音验证的用户被锁定。

### 证据与限制

仅限管理员配置；策略不默认启用。若用户仅以短信/语音作为唯一两步验证方式，策略生效后将无法登录，需提前规划过渡。

[原文](https://workspaceupdates.googleblog.com/2019/03/more-control-over-2-step-verification-security-phone-sms.html)
