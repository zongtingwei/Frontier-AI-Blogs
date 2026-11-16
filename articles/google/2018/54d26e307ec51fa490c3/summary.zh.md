---
article_id: 54d26e307ec51fa490c3
source_content_hash: 9e8bebed8be27d74c675cb994a195dfa1b340fd19179550072d93637dd18e63c
generated_at: '2026-11-16T12:43:14+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 9e8bebed8be27d74c675
source_anchor: can search, write, delete, and archive up to 90 days of messages
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:13+00:00'
  source_content_hash: 9e8bebed8be27d74c675cb994a195dfa1b340fd19179550072d93637dd18e63c
  reading_scope: full_text
---

# 新版 Gmail 支持离线工作

博客介绍新版 Gmail 在 Chrome 浏览器（v61 或更高）中的原生离线功能，用户可在无网络时搜索、撰写、删除和归档最多 90 天的邮件。该功能默认关闭，需管理员先在 Admin 控制台为域名启用，用户再在设置中的 Offline 标签开启，并可设置登出时是否删除本地离线数据。官方建议用户卸载旧版 Gmail Offline Chrome 应用。

**阅读价值：**组织和用户可按文中步骤开启离线 Gmail，保障出差或无网络环境下的邮件处理；管理员可勾选登出时强制删除离线数据以控制本地数据留存。

**证据与限制：**当时仅面向参与新版 Gmail Early Adopter Program（EAP）的客户；需新版 Gmail 和 Chrome v61+；Gmail Offline Chrome 应用未来将停止工作。

[原文](https://workspaceupdates.googleblog.com/2018/05/work-offline-in-new-gmail.html)
