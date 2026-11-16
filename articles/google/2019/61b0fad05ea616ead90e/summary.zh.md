---
article_id: 61b0fad05ea616ead90e
source_content_hash: 11e899ac07cc47b8b3bef43674571776694c7fe5340e74f02c546e1dba5804dd
generated_at: '2026-11-16T12:49:20+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 11e899ac07cc47b8b3be
source_anchor: With context-aware access, you can set up different access levels based
  on a user’s identity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:20+00:00'
  source_content_hash: 11e899ac07cc47b8b3bef43674571776694c7fe5340e74f02c546e1dba5804dd
  reading_scope: full_text
---

# G Suite 上线动态上下文访问控制

G Suite Enterprise 和 G Suite Enterprise for Education 域正式提供 Context-aware access。管理员可根据用户身份以及请求位置、设备安全状态和 IP 地址设置不同访问级别，例如限制非企业 Wi-Fi 外的 Gmail 访问，或要求设备存储加密后才能访问 Drive。该功能默认关闭，可在组织部门级别启用。

**阅读价值：**适合把组织安全策略落实到具体访问条件，在不依赖 VPN 的情况下对 Gmail、Drive 和其他 G Suite 资源实施更细粒度控制。

**证据与限制：**这是管理员功能，支持范围限于 G Suite Enterprise、G Suite Enterprise for Education 和 Cloud Identity Premium；博客给出的是配置示例，没有报告安全事件减少、效率提升或因果效果。

[原文](https://workspaceupdates.googleblog.com/2019/10/context-aware-access-available.html)
