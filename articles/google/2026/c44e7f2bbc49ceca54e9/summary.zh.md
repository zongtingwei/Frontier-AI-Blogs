---
article_id: c44e7f2bbc49ceca54e9
source_content_hash: 966318d86d10101e2b9857f2407aa2a35bc16c4f8df99eaef4ee7952b2b2159f
generated_at: '2026-11-16T12:42:54+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 966318d86d10101e2b98
source_anchor: Google’s introducing a 2029 timeline to secure the quantum era with
  post-quantum cryptography (PQC) migration
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:54+00:00'
  source_content_hash: 966318d86d10101e2b9857f2407aa2a35bc16c4f8df99eaef4ee7952b2b2159f
  reading_scope: full_text
---

# Google 公布 2029 年后量子密码迁移时间表

博客介绍 Google 为后量子密码（PQC）迁移设定的 2029 年时间表，该时间表基于量子计算硬件、量子纠错及量子分解资源估算的进展。Google 调整了威胁模型，优先为认证服务迁移 PQC，理由是“先存储后解密”攻击使加密面临的威胁已经存在，而数字签名的威胁出现在密码学相关量子计算机（CRQC）出现之前需要完成迁移。博客同时介绍 Android 17 集成符合 NIST 标准的 ML-DSA 数字签名保护，以及在 Chrome、Cloud 中已有的 PQC 支持。

**阅读价值：**为需要规划后量子迁移的工程团队提供时间表参考和威胁模型排序思路（认证服务优先），可对照评估自身系统的 PQC 迁移优先级。

**证据与限制：**2029 年时间表为 Google 自设目标，CRQC 的出现时间仍是不确定的技术预测；相关量子进展的引用（硬件、纠错、资源估算）均为研究性判断，迁移实际完成情况以 Google 后续更新为准。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/cryptography-migration-timeline)
