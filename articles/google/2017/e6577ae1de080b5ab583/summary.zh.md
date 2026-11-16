---
article_id: e6577ae1de080b5ab583
source_content_hash: 0ecbdaa68675d07b96be5cba1073a07772a3d7631d384996faf557587714238c
generated_at: '2026-11-16T12:43:20+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0ecbdaa68675d07b96be
source_anchor: We’re now adding SAML integration for 11 additional applications
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:19+00:00'
  source_content_hash: 0ecbdaa68675d07b96be5cba1073a07772a3d7631d384996faf557587714238c
  reading_scope: full_text
---

# G Suite 预集成 SAML 应用目录新增 11 个第三方应用

博客介绍 G Suite 单点登录（SSO）支持 OpenID Connect 和 SAML 两种标准，当时目录中已有 800 多个预集成 SSO 应用，并新增 11 个 SAML 集成应用：&frankly、Bonusly、HelloSign、Salsify、Sequr、Small Improvements、SpaceIQ、StatusHub、Symantec Web Security Service (WSS)、ThousandEyes 和 PurelyHR。预集成应用相比“自定义 SAML 应用”安装更简便，后者仍可用于安装任何支持 SAML 的第三方应用。

**阅读价值：**帮助管理员判断目标应用是否可直接启用预集成 SSO，以及何时需改用自定义 SAML 应用配置。

**证据与限制：**发布于 2017 年 12 月，仅影响管理员，采用逐步推送（可能超过 3 天），覆盖所有 G Suite 版本；应用清单为当时状态，不代表目录现状。

[原文](https://workspaceupdates.googleblog.com/2017/12/eleven-third-party-applications-added.html)
