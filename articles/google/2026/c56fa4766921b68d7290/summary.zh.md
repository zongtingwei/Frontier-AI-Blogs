---
article_id: c56fa4766921b68d7290
source_content_hash: aa62cb4f0a75346890cf77189b6c433e6d75d83f6cad6358df4237d65aee4b3c
generated_at: '2026-12-16T12:53:46+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: aa62cb4f0a75346890cf
source_anchor: Encryption is enforced “in place”, preserving the file’s original URL.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:46+00:00'
  source_content_hash: aa62cb4f0a75346890cf77189b6c433e6d75d83f6cad6358df4237d65aee4b3c
  reading_scope: full_text
---

# Google Workspace 测试按策略自动应用客户端加密

博客介绍，Policy-Based Enforcement 测试版让管理员通过 Workspace Rules Engine 自动对符合条件的敏感文件应用客户端加密，替代用户手动制作加密副本并删除原件。加密原地执行并保留原 URL，覆盖我的云端硬盘和共享云端硬盘中的 Google、Microsoft Office、PDF及图片等受支持文件；用户会收到通知，管理员可在 SIT 审计并接收 KACLS 异常警报。

**阅读价值：**帮助安全团队把加密嵌入既有数据治理规则，集中保护敏感文件并监控执行结果，为严格合规要求提供控制手段。

**证据与限制：**仅限加入测试白名单、拥有 Enterprise Plus 的 Assured Controls 或 Assured Controls Plus 客户，默认关闭且需申请配置；支持 ITAR、EAR、HIPAA 等要求不等于保证合规。

[原文](https://workspaceupdates.googleblog.com/2026/11/automatically-apply-client-side-encryption-to-confidential-Editors-and-Drive-files-now-available-in-Beta.html)
