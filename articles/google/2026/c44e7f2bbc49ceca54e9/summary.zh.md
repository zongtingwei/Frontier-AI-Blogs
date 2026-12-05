---
article_id: c44e7f2bbc49ceca54e9
source_content_hash: 78d3f5d7516e9933a193d7b9f45f42963e3a931e91ce0a0ce1ce12819b10315d
generated_at: '2026-12-05T00:42:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 78d3f5d7516e9933a193
source_anchor: Google’s introducing a 2029 timeline to secure the quantum era with
  post-quantum cryptography (PQC) migration.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-05T00:42:33+00:00'
  source_content_hash: 78d3f5d7516e9933a193d7b9f45f42963e3a931e91ce0a0ce1ce12819b10315d
  reading_scope: full_text
---

# Google 宣布 2029 年后量子密码学迁移时间线

Google 官方博客宣布 2029 年完成向后量子密码学（PQC）迁移的时间线，依据量子计算硬件、纠错和量子分解资源估算的进展调整。博客指出加密面临“先存储后解密”的现实威胁，数字签名则需在密码学相关量子计算机（CRQC）出现前完成迁移，因此威胁模型优先保护认证服务。博客介绍 Android 17 将按 NIST 标准集成基于 ML-DSA 的 PQC 数字签名保护，并提及 Chrome 与 Cloud 的既有 PQC 支持及 Cloud 博客的企业准备指南。

**阅读价值：**帮助工程团队了解 Google 制定的 PQC 迁移时间线和威胁模型排序思路，作为规划自身认证服务与数字签名迁移、参考企业准备指南的依据。

**证据与限制：**内容为 Google 官方立场与时间表，依赖其对量子计算进展的判断；具体技术细节（如 ML-DSA 集成）指向其他博客，本文未展开。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/cryptography-migration-timeline)
