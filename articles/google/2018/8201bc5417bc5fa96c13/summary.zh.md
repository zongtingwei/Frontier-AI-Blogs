---
article_id: 8201bc5417bc5fa96c13
source_content_hash: 96a8392ebe6ce13477be2b46e0e1318548113aaa9bb79724e0c65ff4bb2c1188
generated_at: '2026-11-16T12:46:41+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 96a8392ebe6ce13477be
source_anchor: We used our VM Live Migration technology to perform the updates with
  no user impact
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:41+00:00'
  source_content_hash: 96a8392ebe6ce13477be2b46e0e1318548113aaa9bb79724e0c65ff4bb2c1188
  reading_scope: full_text
---

# Google 说明 CPU 漏洞对 Cloud、G Suite 与 Chrome 客户的影响

博客介绍 Google Project Zero 发现的影响现代微处理器的行业性 CPU 漏洞后各产品的应对：G Suite 应用已全部更新以阻断已知攻击向量，用户无需操作；GCP 已借助 VM Live Migration 在无停机、无强制维护窗口、无需重启的情况下完成更新。自建操作系统镜像的客户可能需自行打补丁，Chrome 用户可启用 Site Isolation 作为额外加固。

**阅读价值：**帮助 GCP、G Suite 与 Chrome 客户判断自身是否需要采取行动，并指引自建系统镜像客户查阅安全公告、指导 Chrome 用户开启 Site Isolation。

**证据与限制：**为当时（2018 年初）的产品防护状态说明；自建操作系统客户仍需自行更新，后续更新需查看 Compute Engine 安全公告页面。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/what-google-cloud-g-suite-and-chrome-customers-need-know-about-industry-wide-cpu-vulnerability)
