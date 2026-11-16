---
article_id: 6629afab7fec4bf6d003
source_content_hash: 370db032b483def4a1ef8e7537fe6a156a392d679d05baac77bbbff34aead6d8
generated_at: '2026-11-16T11:09:02+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 370db032b483def4a1ef
source_anchor: protect today's Meet traffic from the theoretical risk of being harvested
  and decrypted by a future quantum computer
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:02+00:00'
  source_content_hash: 370db032b483def4a1ef8e7537fe6a156a392d679d05baac77bbbff34aead6d8
  reading_scope: full_text
---

# Google Meet 通话开始采用后量子密码学

博客介绍 Google Meet 通话即日起启用后量子密码学（PQC），首先覆盖笔记本电脑网页客户端和会议室硬件，移动端支持即将推出。此举旨在防范未来密码学相关量子计算机的威胁，特别是“先存储、后解密”的收集风险；博客同时说明此类量子计算机目前尚不存在。Meet 此前已对客户端加密（CSE）通话使用量子安全加密，本次更新对用户不可见，管理员和用户无需任何操作，自10月12日起在网页端和会议室硬件上逐步推出。

**阅读价值：**安全与合规团队可了解 Meet 加密升级的覆盖范围、时间表及零配置特性，用于评估自身通信基础设施的量子安全迁移进展；博客还链接了 Google Cloud 的 PQC 路线图等参考资源。

**证据与限制：**移动端支持在博客发布时尚未上线；威胁属理论性风险（现无密码学相关量子计算机），防护针对的是未来解密已收集流量的可能性。

[原文](https://workspaceupdates.googleblog.com/2026/10/google-meet-now-uses-post-quantum-cryptography.html)
