---
article_id: 84fb417b69edc5cb8411
source_content_hash: a1fada8f4cdd284c35a9800c582ad8e84a8a92eae58b56dc99513f86d803a18b
generated_at: '2026-11-16T12:41:28+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: a1fada8f4cdd284c35a9
source_anchor: passkeys are 2x faster and 4x less error prone
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:27+00:00'
  source_content_hash: a1fada8f4cdd284c35a9800c582ad8e84a8a92eae58b56dc99513f86d803a18b
  reading_scope: full_text
---

# Google Workspace 开放测试版支持 passkey 免密码登录

博客介绍 Google Workspace 在开放测试版中启用 passkey，管理员可允许用户在登录 Workspace 应用时用指纹、面部识别等屏幕锁机制跳过密码。该功能基于行业标准和公钥加密协议，支持 Android、ChromeOS、iOS、macOS、Windows 等平台，生物特征数据不会发送到 Google 服务器。Google 早期数据（2023年3-4月）显示 passkey 登录比密码快2倍、出错率低4倍。

**阅读价值：**管理员可参考文中的 Admin console 设置步骤（安全 > 无密码）决定是否允许用户跳过密码；默认关闭，用户仍可将 passkey 用作两步验证方法。

**证据与限制：**2倍速度与4倍错误率数据来自 Google 自报的2023年3-4月早期数据，非独立评测；功能当时为开放测试版，2023年6月5日起逐步推送，具体可用性以官方文档为准。

[原文](https://workspaceupdates.googleblog.com/2023/06/passkey-open-beta.html)
